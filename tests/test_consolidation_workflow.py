
from src.data_loader import load_all_sources
from src.consolidation_workflow import build_consolidation_review_pack


def get_review_pack():
    return build_consolidation_review_pack(load_all_sources())


def test_review_pack_contains_expected_outputs():
    result = get_review_pack()

    assert result["status"] == "CONSOLIDATION_REVIEW_REQUIRED"
    assert result["posting_status"] == "NO_JOURNALS_POSTED"
    assert len(result["adjusted_trial_balance"]) == 98
    assert len(result["translated_trial_balance"]) == 98
    assert len(result["translation_exceptions"]) == 5


def test_validation_clear_journal_count():
    result = get_review_pack()

    assert result["validation_clear_journal_count"] == 15


def test_proposed_journals_are_balanced_individually():
    result = get_review_pack()
    journals = result["proposed_journals"]

    assert len(journals) == 12

    for _, journal in journals.groupby("journal_id"):
        debit = sum(journal["debit"])
        credit = sum(journal["credit"])

        assert round(debit, 2) == round(credit, 2)


def test_all_proposed_journals_require_review():
    result = get_review_pack()
    journals = result["proposed_journals"]

    assert set(journals["approval_status"]) == {
        "REVIEW_REQUIRED_NOT_POSTED"
    }


def test_india_fctr_allocation_reconciles():
    result = get_review_pack()
    fctr = result["india_fctr"]

    assert (
        fctr["parent_fctr_gbp"] + fctr["nci_fctr_gbp"]
        == fctr["total_india_translation_difference_gbp"]
    )


def test_data_quality_issues_are_preserved():
    result = get_review_pack()

    assert len(result["data_quality_issues"]) == 3
