"""Contract checklist for the Producer workflow; run integration checks with backend deps installed."""
REQUIRED_FIELDS = {
    'production_city', 'currency', 'budget_ceiling', 'estimated_budget',
    'shoot_days', 'start_date', 'end_date', 'locations', 'cast_requirements',
    'crew_requirements', 'equipment', 'schedule', 'risks', 'approval_status', 'notes'
}
ALLOWED_APPROVAL_STATES = {'draft', 'under_review', 'approved', 'rejected'}

def test_producer_contract_constants():
    assert len(REQUIRED_FIELDS) == 15
    assert ALLOWED_APPROVAL_STATES == {'draft', 'under_review', 'approved', 'rejected'}
