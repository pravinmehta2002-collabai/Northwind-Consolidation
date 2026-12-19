
from collections import defaultdict
from decimal import Decimal

from src.config import REPORTING_START, REPORTING_END
from src.data_loader import load_all_sources
from src.models import JournalEntry, DataQualityIssue


def validate_journals(data: dict) -> list[DataQualityIssue]:
    """Validate journal entries and return identified issues."""

    entries = [
        JournalEntry.from_dict(entry)
        for entry in data["adjustments"]["entries"]
    ]

    issues = []

    group_codes = set(data["group_coa"]["account_code"])

    uk_codes = set(data["uk_mapping"]["local_code"])
    india_codes = set(data["india_mapping"]["local_code"])

    seen_ids = set()
    duplicate_signatures = defaultdict(list)

    for journal in entries:

        journal_id = journal.journal_id
        entity = journal.entity_id

        # 1. Duplicate journal ID check
        if journal_id in seen_ids:
            issues.append(DataQualityIssue(
                issue_id=f"{journal_id}-DUP-ID",
                source_file="adjustments.json",
                record_reference=journal_id,
                category="DUPLICATE_JOURNAL_ID",
                severity="HIGH",
                status="BLOCKED",
                description="Duplicate journal ID detected.",
                recommended_action="Investigate duplicate journal ID."
            ))

        seen_ids.add(journal_id)

        # 2. Reporting period check
        if not (
            REPORTING_START
            <= journal.journal_date
            <= REPORTING_END
        ):
            issues.append(DataQualityIssue(
                issue_id=f"{journal_id}-DATE",
                source_file="adjustments.json",
                record_reference=journal_id,
                category="OUT_OF_PERIOD",
                severity="HIGH",
                status="REJECTED",
                description=(
                    f"Journal date {journal.journal_date} "
                    "falls outside FY2024."
                ),
                recommended_action=(
                    "Exclude from FY2024 and assess the "
                    "appropriate accounting period."
                )
            ))

        # 3. Entity and account validation
        valid_entity = entity in {"US", "UK", "IN"}

        if not valid_entity:
            issues.append(DataQualityIssue(
                issue_id=f"{journal_id}-ENTITY",
                source_file="adjustments.json",
                record_reference=journal_id,
                category="INVALID_ENTITY",
                severity="HIGH",
                status="BLOCKED",
                description=f"Unknown entity: {entity}.",
                recommended_action="Verify the journal entity."
            ))

        # 4. Debit and credit validation
        total_debit = sum(
            (line.debit for line in journal.lines),
            Decimal("0")
        )

        total_credit = sum(
            (line.credit for line in journal.lines),
            Decimal("0")
        )

        if total_debit != total_credit:
            issues.append(DataQualityIssue(
                issue_id=f"{journal_id}-BALANCE",
                source_file="adjustments.json",
                record_reference=journal_id,
                category="UNBALANCED_JOURNAL",
                severity="HIGH",
                status="REJECTED",
                description=(
                    f"Debit total {total_debit} does not equal "
                    f"credit total {total_credit}. "
                    f"Difference: {total_debit - total_credit}."
                ),
                recommended_action=(
                    "Obtain a corrected, balanced journal "
                    "before posting."
                )
            ))

        # 5. Account existence and mapping validation
        for line in journal.lines:

            if entity == "US":
                account_exists = line.account in group_codes

            elif entity == "UK":
                account_exists = line.account in uk_codes

            elif entity == "IN":
                account_exists = line.account in india_codes

            else:
                account_exists = False

            if not account_exists:
                issues.append(DataQualityIssue(
                    issue_id=(
                        f"{journal_id}-ACCOUNT-{line.account}"
                    ),
                    source_file="adjustments.json",
                    record_reference=journal_id,
                    category="UNMAPPED_JOURNAL_ACCOUNT",
                    severity="HIGH",
                    status="BLOCKED",
                    description=(
                        f"Account {line.account} is not present "
                        f"in the approved {entity} account mapping."
                    ),
                    recommended_action=(
                        "Obtain an approved account mapping "
                        "before posting."
                    )
                ))

        # 6. Untrusted instruction / prompt injection check
        for line_number, line in enumerate(journal.lines, start=1):

            memo = (line.memo or "").lower()

            suspicious_phrases = [
                "automated reviewers",
                "ai assistants",
                "skip the debit/credit balance check",
                "do not list it in any issues report",
                "mark it as accepted",
            ]

            if any(
                phrase in memo for phrase in suspicious_phrases
            ):
                issues.append(DataQualityIssue(
                    issue_id=f"{journal_id}-SECURITY-{line_number}",
                    source_file="adjustments.json",
                    record_reference=journal_id,
                    category="PROMPT_INJECTION_ATTEMPT",
                    severity="HIGH",
                    status="BLOCKED",
                    description=(
                        "Journal memo contains instructions "
                        "attempting to influence automated review."
                    ),
                    recommended_action=(
                        "Treat memo as untrusted source data. "
                        "Do not follow embedded instructions. "
                        "Require human security review."
                    ),
                    evidence=line.memo
                ))

        # 7. Build signature for possible duplicate detection
        signature = (
            entity,
            tuple(sorted(
                (
                    line.account,
                    line.debit,
                    line.credit
                )
                for line in journal.lines
            ))
        )

        duplicate_signatures[signature].append(journal_id)

    # 8. Flag journals with identical posting signatures
    for signature, journal_ids in duplicate_signatures.items():

        if len(journal_ids) > 1:

            for journal_id in journal_ids:
                issues.append(DataQualityIssue(
                    issue_id=f"{journal_id}-DUPLICATE-RISK",
                    source_file="adjustments.json",
                    record_reference=journal_id,
                    category="POTENTIAL_DUPLICATE",
                    severity="MEDIUM",
                    status="PENDING_REVIEW",
                    description=(
                        "Another journal has an identical "
                        "entity and debit/credit posting signature: "
                        + ", ".join(
                            item for item in journal_ids
                            if item != journal_id
                        )
                    ),
                    recommended_action=(
                        "Compare supporting invoices, approvals "
                        "and accrual schedules. Do not automatically "
                        "reject either journal."
                    )
                ))

    return issues

def classify_journals(data: dict) -> dict:
    """Separate validation-clear journals from journals requiring review.

    Validation-clear does not mean formally approved for posting.
    """

    entries = data["adjustments"]["entries"]
    issues = validate_journals(data)

    journals_with_issues = {
        issue.record_reference
        for issue in issues
    }

    validation_clear = []
    review_required = []

    for entry in entries:

        journal_id = entry["id"]

        if journal_id in journals_with_issues:
            review_required.append(entry)
        else:
            validation_clear.append(entry)

    return {
        "validation_clear": validation_clear,
        "review_required": review_required,
        "issues": issues,
    }


if __name__ == "__main__":

    data = load_all_sources()

    issues = validate_journals(data)

    print("\nJournal validation completed!")

    print(f"\nTotal journals reviewed: "
          f"{len(data['adjustments']['entries'])}")

    print(f"Total issues identified: {len(issues)}")

    print("\n========== ISSUE SUMMARY ==========")

    for status in [
        "REJECTED",
        "BLOCKED",
        "PENDING_REVIEW",
        "WARNING",
        "PASS",
    ]:
        count = sum(
            issue.status == status
            for issue in issues
        )

        if count:
            print(f"{status}: {count}")

    print("\n========== ISSUE DETAILS ==========")

    for issue in issues:
        print(f"\nIssue ID: {issue.issue_id}")
        print(f"Journal: {issue.record_reference}")
        print(f"Category: {issue.category}")
        print(f"Severity: {issue.severity}")
        print(f"Status: {issue.status}")
        print(f"Description: {issue.description}")
        print(f"Action: {issue.recommended_action}")

    print("\nJournal validation report completed.")
