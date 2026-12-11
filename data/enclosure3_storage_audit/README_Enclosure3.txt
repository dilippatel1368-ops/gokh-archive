Enclosure 3 - Storage audit script and output table
Gulf of Khambhat Freshwater Reservoir Project - reply to the IIT Bombay technical review

Files
  GoKh_storage_audit_script_20-11-26.py   the calculation (Python 3)
  GoKh_storage_audit_20-11-26.csv         its output: the corrected stage-area-volume table (Section 8.3 of Enclosure 1)

To reproduce
  1. Place gebco_2026_n22.5_s20.0_w71.0_e73.0.nc from Enclosure 4 in the same folder as the script.
  2. Python 3 with netCDF4, numpy and scipy installed.
  3. Run the script. It writes GoKh_storage_audit_output.csv, which gives the fixed-domain columns of the
     enclosed table: area, volume, water spread after drawdown, volume held in pockets, and volume drained
     from FRL. (Checked on 24 November 2026: identical to those columns.)

Basis: GEBCO 2026 15 arc-second grid; barrier A-B-C-D as in the Technical Submission; fixed domain within
3 km of the present shoreline. The enclosed table also carries, for comparison, the figures of the 9 September 2026 edition
("paper_" columns), the same levels recomputed with the water body re-traced at each level
("reproduced_connected_" columns, which reproduce the earlier error), and the number of pockets.
Those comparison columns are not written by the script.

Dilip D. Patel, Surat
