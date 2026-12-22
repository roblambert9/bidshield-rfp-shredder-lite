# BidShield RFP Shredder Lite

Free, open-source, 100% local Python starter script that extracts English mandatory requirement lines (`shall`, `shall not`, `must`, `must not`, `is required`, `are required`, `mandatory`) from RFP and SAM.gov solicitation PDFs into a clean CSV with PDF page citations.

Zero cloud uploads. Zero external API calls. Zero LLM hallucinations.

**Topics:** `rfp` `compliance-matrix` `govcon` `sam-gov` `python` `proposal-management`

## Quick Start

```bash
pip install pdfplumber
python3 shred_lite.py solicitation.pdf sow.pdf -o requirements.csv
```

If `pdfplumber` is not installed, `shred_lite.py` automatically falls back to `pypdf` (`pip install pypdf`).

## Real Example Output

Running `python3 shred_lite.py sample_rfp.pdf -o examples/sample_output.csv` produces:

```csv
req_id,source_doc,pdf_page,keyword,requirement_text,owner,status,response_page,notes
REQ-001,sample_rfp.pdf,1,SHALL,The contractor shall deliver the final report within 30 calendar days of award.,,Not started,,
REQ-002,sample_rfp.pdf,1,MUST,Offerors must submit pricing in a separate PDF file labeled Volume II.,,Not started,,
REQ-003,sample_rfp.pdf,2,MUST NOT,The vendor must not transmit solicitation attachments to public cloud services.,,Not started,,
REQ-004,sample_rfp.pdf,2,IS REQUIRED,A signed SF-1449 cover sheet is required with every proposal submission.,,Not started,,
```

See `examples/sample_output.csv` and the included free 1-page gate checklist (`Pre-Submission-Checklist.md`).

## Free Preview & Upgrade Path

Want to move from a raw keyword CSV to an executive-ready compliance matrix?

| Feature | Shredder Lite (This Repo) | BidShield 19-Col Kit ($49 USD) | Done-For-You BidShield |
|---|---|---|---|
| Price | Free (MIT) | $49 USD one-time | $299 CAD Pilot / $499 USD Full |
| Local offline Python extraction | Yes (EN `shall/must`) | Yes (EN + FR `doit/obligatoire`) | Managed for you |
| Output format | CSV (9 columns) | 19-column Excel + CSV + JSON | Delivered ready in Excel |
| Summary KPI Dashboard, Drop-downs & Amendments Log | No | Yes | Yes |
| Risk severity triage (FATAL/HIGH/MEDIUM/LOW) | No | Yes | Yes + manual QA pass |
| 27-row real federal worked example (USDA 12444527Q0003) | No | Yes | N/A |
| Quick-Start Guide (PDF + MD) | No | Yes | N/A |

- **Free 8-row USDA 12444527Q0003 Excel preview:** [Nano Empire AI Storefront](https://nanoempire-bidshield-store.vercel.app/rfp-compliance-matrix-template)
- **Full local EN/FR shredder details:** [SAM.gov Compliance Shredder Guide](https://nanoempire-bidshield-store.vercel.app/sam-gov-compliance-shredder)
- **Buy the full 19-Column EN/FR Kit ($49 USD, instant download):** [Stripe Checkout](https://buy.stripe.com/dRm9AU2vG3eT6if3VKfAc0J)
- **Order a done-for-you Pilot ($299 CAD):** [Stripe Checkout](https://buy.stripe.com/00weVec6g7v9eOLbocfAc0v)
- **Order a done-for-you Full 19-Column Matrix ($499 USD):** [Stripe Checkout](https://buy.stripe.com/14A00k3zK8zdeOL9g4fAc0H)

## Free Pre-Submission Checklist

See [Pre-Submission-Checklist.md](./Pre-Submission-Checklist.md) for a 1-page gate you can run before every federal or commercial submission.

## Honest Limits

- **Not legal or contracting advice.** This script is a working aid only. The bidder remains solely responsible for solicitation compliance.
- **Text-based PDFs only.** It does not OCR scanned image PDFs.
- **Manual review still required.** Keyword extraction can miss obligations buried in complex tables, footnotes, attachments, or clauses incorporated by reference. Always read the complete solicitation and every amendment.

## License

MIT License. Built by [Nano Empire AI](https://nanoempire-bidshield-store.vercel.app/) (Ontario sole proprietorship).
Support: rob@nanoempireai.com
