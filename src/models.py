
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Optional


@dataclass
class JournalLine:
    """Represents one debit or credit line in a journal entry."""

    account: str
    debit: Decimal
    credit: Decimal
    memo: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict) -> "JournalLine":
        return cls(
            account=str(data["account"]),
            debit=Decimal(str(data.get("debit", "0"))),
            credit=Decimal(str(data.get("credit", "0"))),
            memo=data.get("memo"),
        )


@dataclass
class JournalEntry:
    """Represents a complete journal entry."""

    journal_id: str
    entity_id: str
    journal_date: date
    description: str
    prepared_by: str
    lines: list[JournalLine] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "JournalEntry":
        return cls(
            journal_id=str(data["id"]),
            entity_id=str(data["entity"]),
            journal_date=date.fromisoformat(data["date"]),
            description=str(data["description"]),
            prepared_by=str(data["prepared_by"]),
            lines=[
                JournalLine.from_dict(line)
                for line in data["lines"]
            ],
        )


@dataclass
class DataQualityIssue:
    """Represents an issue identified during data quality checks."""

    issue_id: str
    source_file: str
    record_reference: str
    category: str
    severity: str
    status: str
    description: str
    recommended_action: str
    evidence: Optional[str] = None


if __name__ == "__main__":
    from src.data_loader import load_all_sources

    data = load_all_sources()

    journal_data = data["adjustments"]["entries"]

    journals = [
        JournalEntry.from_dict(entry)
        for entry in journal_data
    ]

    print("\nNorthwind data models loaded successfully!")
    print(f"Total journal entries: {len(journals)}")

    first_journal = journals[0]

    print("\n========== SAMPLE JOURNAL ==========")
    print(f"Journal ID: {first_journal.journal_id}")
    print(f"Entity: {first_journal.entity_id}")
    print(f"Date: {first_journal.journal_date}")
    print(f"Description: {first_journal.description}")
    print(f"Number of lines: {len(first_journal.lines)}")

    print("\nJournal lines:")

    for line in first_journal.lines:
        print(
            f"Account: {line.account} | "
            f"Debit: {line.debit} | "
            f"Credit: {line.credit}"
        )
