# Following the evidence numbers across police and laboratory records

The [source manifest](Manifests/MANIFEST_records_2026-12-13.csv) covers 12 PDFs and two appellate opinions added December 13, 2026. Page references count from the first page of each PDF. The [13-row evidence table](Forensics/2008_evidence_crosswalk.csv) connects Boulder Police Department (BPD) numbers to Colorado Bureau of Investigation (CBI) results. Blank fields indicate that the cited documents supply no corresponding entry.

## What happened to the fingernail evidence?

The laboratory reported **insufficient sample remaining for both extracts in June 2008**. Three records show how the physical clippings and the later extracts relate.

| Record | Right hand | Left hand | What the record establishes |
| --- | --- | --- | --- |
| [CBI serology report](../01-Primary-Evidence/Laboratory/1996-12-30%20CBI%20Lab%20Report.pdf), pp. 1, 3 | 14(L) | 14(M) | Submitted December 30, 1996 and completed January 9, 1997. CBI listed the clippings and said it had forwarded portions to its DNA section. It said results would follow separately. |
| [BPD memo, June 13, 2008](../02-Police-Records/Investigative_Memos/2008-06-13_BPD_DNA_extracts.pdf), p. 1 | 62TET → 14L | 63TET → 14M | Police located a sealed packet for checkout. They did not open it to retrieve the individual extracts. |
| [CBI report, June 26, 2008](../01-Primary-Evidence/Laboratory/2008-06-26_CBI_Biological_Sciences_REDACTED.pdf), pp. 1–2 | 14L | 14M | Page 1 identifies both extracts. Page 2 gives the reason neither was analyzed in this submission. |

The 1997 referral alone cannot establish what testing followed. The June 2008 result cannot establish how much original material remains today. A record that would help fill this gap is the separate DNA section report referenced on page 3 of the serology report, with the item numbers intact.

## One DNA profile, two different comparisons

The identifier **GSLDPD99178617** connects the two reports below. The first records a database search. The second compares individual samples with the Denver Police Department profile.

| Document | Where to look | Result |
| --- | --- | --- |
| [Bennett report and FBI search records](../02-Police-Records/Investigative_Memos/2004-01-07_NDIS_search_and_Bennett_report.pdf) | p. 1 links BPD 021TET, CBI 007-2 distal and the profile number. See the FBI letter on p. 4 and search output on pp. 5–6. | The January 7, 2004 National DNA Index System search returned zero candidates across 79,021 forensic and 1,594,279 offender records. Both printouts show the same total of 1,673,300. Count it once. |
| [CBI biological sciences report](../01-Primary-Evidence/Laboratory/2008-06-26_CBI_Biological_Sciences_REDACTED.pdf) | p. 1 lists evidence. Page 2 separates comparisons from items left unanalyzed. | Nine profiles did not match the Denver profile. Items 656A and 656B were also left unanalyzed, with no reason given. The insufficient-sample explanation applies specifically to 14L and 14M. |

The search date comes from the FBI record. Bennett's narrative references January 29 and January 28 for what it describes as the same day. The search output tells us nothing about later searches. A nonmatch concerns the specific profiles compared and cannot by itself determine anyone's involvement.

The [May 16 police memo](../02-Police-Records/Investigative_Memos/2008-05-16_BPD_serology_packets_REDACTED.pdf) describes 38 sealed envelopes under BPD 244TET. Four CBI item numbers recur exactly in June. The memo prints **4/48** beside 548 despite describing 38 envelopes. It also lists **390**, while the laboratory reports **390A-2**. The evidence table preserves both differences and marks the latter correspondence as tentative.

## Reading the Bode records together

Start with page 1 of the [March 24, 2008 report](../01-Primary-Evidence/Laboratory/Bode_2008-03-24.pdf). Bode assigned 2S07-101-04 to the underwear (021TET), -05 to the long johns (020TET), and -06 to a separate cutting (110KKY). Keep the item suffix when looking up a result.

- The [99-page laboratory packet](../01-Primary-Evidence/Laboratory/2008_Bode_2S07-101_lab_packet.pdf) opens with inventory notes on pp. 1–2. Worksheets begin on p. 3 and instrument plots appear from p. 18. Turn to pp. 93–99 for submission, shipping and custody records, especially pp. 95 and 99.
- The [photographs and Bennett memo](../01-Primary-Evidence/Photographs/2007-11-01_Bennett_photo_memo_and_2008_Bode_images.pdf) show marked areas of item -05 on pp. 7–10. The November 2007 memo is on p. 11. Its date does not apply to all the images.
- The [February 11 email](../01-Primary-Evidence/Laboratory/2008-02-11_Bode_email_p4_PARTIAL.pdf) records that the analyst had obtained only the victim's profile from the cuttings discussed at that stage. The available page is numbered 4 of 8. The observation is limited to those cuttings and that point in testing.

## Other records and their scope

| Record | What it documents |
| --- | --- |
| [April 1997 serology report](../01-Primary-Evidence/Laboratory/1997-04-09_CBI_Serology_REDACTED.pdf), pp. 1–2 | CBI detected amylase on exhibit 251, a pillowcase. The report gives no room or contributor. This is a separate exhibit from the [cigarette samples](Forensics/1998-04-01_CBI_Exhibit_446_sources.md). |
| [Horita telephone note](../02-Police-Records/Investigative_Memos/2003-01-13_Horita_CODIS_followup.pdf) | January 2003 discussion of which laboratory could answer inquiries about Denver profiles. |
| [Bennett four-month summary](../02-Police-Records/Investigative_Memos/2003-10-21_Bennett_four_month_summary_pp1-2_EXCERPT.pdf) | The first two pages describe the investigative work reported by October 2003. |
| [Bennett meeting questions](../02-Police-Records/Investigative_Memos/2003-10-21_Bennett_questions_for_CBI.pdf) | See the item list on p. 3 and questions about sample availability and further testing on pp. 4–5. These questions leave the answers open. |
| [February 1997 district attorney's brief](Reference/Court_Filings_and_Orders/1997-02-18_DA_brief_to_extend_warrant_sealing.pdf) | The prosecution requested continued sealing of three December warrants. The filing gives the prosecution's position. |
| [Arndt v. Koby](Reference/Court_Filings_and_Orders/2002-10-31_Arndt_v_Koby_Tenth_Circuit.html) | Tenth Circuit opinion on public employee speech and related claims. |
| [Hoffmann-Pugh v. Keenan](Reference/Court_Filings_and_Orders/2003-08-06_Hoffmann_Pugh_v_Keenan_Tenth_Circuit.html) | Tenth Circuit opinion concerning grand jury secrecy, separate from the defamation litigation. |

## How to check the copies

The manifest records the public source or citation, file status, page counts and SHA-256 digests. The forensic scans came from a public mirror. The hashes allow byte comparisons and do not authenticate the originals. Three copies have personal details redacted on page 1. The Bennett excerpt omits pages 3–4 to avoid redistributing internal access information. The Bode email was already partial at the source.

Use the adjacent `.pages.txt` files for searching. Check every identifier and result against the page image. In the Bode packet, the text for pp. 3–92 retains only opening lines for navigation. OCR sometimes renders the case prefix `2S07` as `2807`.
