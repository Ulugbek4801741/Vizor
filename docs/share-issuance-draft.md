# VIZOR — Share Issuance & Digital Register (Draft)

**Status:** Technical planning draft only — not a legal share issue, offer, subscription, or investment product.  
**Project:** VIZOR standalone learning platform.  
**Planning valuation supplied by founder:** USD 5,000.  
**Proposed unit count:** 2,000,000 units (not yet legally authorized or issued).

## 1. Arithmetic model

If (and only if) USD 5,000 is adopted as the equity value for 100% of the company and the fully diluted capitalization is exactly 2,000,000 equal-ranking units, the indicative arithmetic is:

- Implied value per unit: USD 5,000 / 2,000,000 = USD 0.0025.
- This is a planning calculation, not a public offering price, market price, par/nominal value, or promise of return.
- USD is not assumed to be the legally permitted nominal currency for any Uzbek joint-stock share. Legal form, denomination, registration, and applicable local rules must be confirmed before issuance.

The founder has not yet approved a cap table or founder/investor/team allocation. No allocation is assumed in this draft.

## 2. Product scope

Build a separate VIZOR financial-administration module without changing the learning platform's existing user experience:

1. Issuance planning dashboard: proposed maximum units, reserved/issued/outstanding counters, valuation assumptions, and draft status.
2. Shareholder register: legal holder identity reference, holding quantity, class, effective date, and status. Store only the minimum personal data required; protect sensitive identity data.
3. Transaction ledger: append-only records for proposed, approved, rejected, and reversed transfers/issuances.
4. Role-based administration: read-only auditor, registrar/operator, and two-person approval for sensitive actions.
5. Reconciliation: register balances must equal the sum of approved ledger entries.
6. Export: dated CSV/PDF register snapshots and audit log.
7. Optional blockchain adapter only after legal and security review; the off-chain legal register remains authoritative unless applicable law and approved issuance documents say otherwise.

## 3. Hard safety gates

Until the issuer's legal form and all required approvals are confirmed:

- Do not mint or deploy a token representing equity.
- Do not accept subscriptions, investor money, deposits, or payments.
- Do not publish a sale price or claim that units are legally issued shares.
- Do not enable transfers, trading, or exchange listing.
- Show a persistent label: **“Draft model — not issued, not for sale.”**

Before enabling any live issuance, obtain qualified Uzbekistan legal advice and confirm the current requirements with the competent regulator and relevant licensed market infrastructure. A Bitget application or listing is a separate process and is never guaranteed by this prototype.

## 4. Suggested data model

- `issuance_plans`: id, issuer_id, legal_form, status, valuation_currency, planning_valuation, proposed_unit_count, created_at, approved_at.
- `share_classes`: id, issuance_plan_id, class_code, rights_document_ref, nominal_value, nominal_currency.
- `holders`: id, holder_reference, holder_type, verification_status, created_at.
- `holdings`: id, holder_id, share_class_id, quantity, status, effective_at.
- `ledger_entries`: id, entry_type, from_holder_id, to_holder_id, share_class_id, quantity, status, reference, created_at, approved_by.
- `approval_events`: id, ledger_entry_id, approver_id, decision, created_at.
- `audit_events`: id, actor_id, action, object_type, object_id, metadata, created_at.

Use database transactions, unique constraints, non-negative balance checks, immutable audit events, and idempotency keys for all state-changing requests. Never store private keys or identity-document images in ordinary ledger rows.

## 5. Required decisions before implementation of live issuance

1. Exact registered issuer name and jurisdiction.
2. Legal form (for example, LLC/MChJ or JSC/AJ) and whether it is legally able to issue the intended instrument.
3. Whether USD 5,000 is pre-money or post-money valuation, and the valuation date/basis.
4. Authorized capital and legally approved share count/class/nominal value in the issuer's registration documents.
5. Founder and other holder allocations approved by the founders and documented legally.
6. Registrar/custody model, investor eligibility, disclosures, tax treatment, and transfer restrictions.
7. Whether a token is legally permitted and what rights it represents.

## 6. Acceptance tests for a non-trading prototype

- Draft issuance plan can be created and edited by authorized administrators.
- Draft status is visible on every relevant screen.
- No public buy/sell, deposit, withdrawal, or transfer endpoint is exposed.
- Approved ledger entries reconcile exactly with holder balances.
- Duplicate requests are rejected safely using idempotency keys.
- Unauthorized users cannot view protected holder data or approve entries.
- Every administrative change is audit logged.
- Automated tests cover zero, negative, over-issuance, duplicate, and unauthorized operations.

## 7. Initial configuration (planning only)

```json
{
  "project": "VIZOR",
  "planning_valuation": {
    "amount": 5000,
    "currency": "USD",
    "status": "unverified_founder_estimate"
  },
  "proposed_units": 2000000,
  "implied_value_per_unit": 0.0025,
  "implied_value_currency": "USD",
  "issuer_legal_form": "pending_registration",
  "cap_table": "not_approved",
  "issuance_status": "draft_not_issued",
  "trading_enabled": false,
  "deposits_enabled": false,
  "transfers_enabled": false,
  "exchange_listing_status": "not_applied"
}
```

---
This document is a product/engineering specification, not legal, tax, valuation, or investment advice. The USD 5,000 estimate and 2,000,000 proposed units are founder-provided planning inputs and must not be represented as an independently verified valuation or issued securities.
