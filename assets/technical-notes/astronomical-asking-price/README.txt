When an astronomical asking price becomes the realized price: Technical note
Data and code

FOLDERS
  tables/   Every table in the note as a CSV file.
  scripts/  The Python scripts.
  output/   The saved output of each script (same file name). build.py and disp.py have no saved output.

DATA
The analysis uses the Federal IDR public use files for 2025, Q1 to Q4, published by the Centers for
Medicare & Medicaid Services. They are not copied here because of their size. Download the CSV versions from
https://www.cms.gov/nosurprises/policies-and-resources/reports

SHA-256 of the zip files used (downloaded December 24, 2026):
a7135f5b9d467fafa25bd5ca20d4b643dffd76113284a50b058e0702c90c668a  federal-idr-puf-2025-q1.zip
eb4a21c6e4a4c298fa197fc945d0ce34605b9449b0557c29e60f8761ad76e424  federal-idr-puf-2025-q2.zip
f31566114391f01fb8c948a9d34f672a636e0402ab9cfa137dacce95db0ed0f8  federal-idr-puf-2025-q3.zip
60cac5a2c8af73418312974be14f7e225d560b0d2faed2bf3e20688dc317ada9  federal-idr-puf-2025-q4.zip

HOW TO RUN
1. pip install duckdb pandas scipy
2. Unzip the CMS files into /root/idr/csv/. The scripts keep their database at /root/idr/idr.duckdb.
   To use another location, change those two paths in the scripts.
3. Run in this order:
   build.py   creates table oon (all line items)
   a1.py      creates table d (decided line items)
   disp.py    creates table disp (one row per dispute)
   a2 to a8   a6 creates table qp (dollar amounts)
   b1 to b5   b2 creates table c (contested line items with a positive offer)
   n1 to n7

WHICH SCRIPT PRODUCES WHICH TABLE
See Appendix B of the note.

READING THE OUTPUT FILES
A few labels in the output predate the final note:
  - n1_gapfill, "Table1", and n4_cluster_se, "Table 1", are Table 2 in the note.
  - n4_cluster_se, "Table 2", is Table 4 in the note.
  - n2_within_provider, "as published (N/R pooled as one provider)", is the "All line items" column of Table 5.
  - n3_arbitrator_fe, "archived", is the within-cell mean, and "FE" is the fixed-effects estimate.
In the column names, po is the provider's offer, ho the plan's offer, and wo the award, all as multiples of the QPA.
