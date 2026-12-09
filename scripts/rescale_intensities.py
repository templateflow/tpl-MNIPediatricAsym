"""Write a res-1 average of tpl-MNIPediatricAsym (T1w, T2w or PD) from the MNI's file.

The MNI's NIfTI distribution of the NIHPD Objective 1 atlases (nihpd_asym_<range>_nifti.zip,
July 2010) stores each 1 mm average as int16 with its own scl_slope (about 0.0015) and
scl_inter (about 50), on the MNI's 0 to 100 scale. The copies added to TemplateFlow in June
2019 held int(x) of the MNI's values x (scripts/sanitize.py cast the data to int16 without
scaling): about 100 distinct values, each value lowered by 0.5 on average.

This script reads the MNI's values x and stores round(x / slope) as int16, with scl_slope =
max(x[x > 0]) / 32767 and scl_inter 0: the largest value sets the scale. The file reads as the
MNI's values within half a step (about 0.0016), and a background near 0 is stored near 0. A
value below -max(x) would not fit in int16 (casting would wrap it to a bright value), so the
script stops instead. Grid, affine and header follow the MNI's file, with sform and qform
codes 4 (MNI152: the averages are in the ICBM152 stereotaxic space) and millimetre units.

Usage: python rescale_intensities.py MNI_FILE OUT_FILE
e.g.   python rescale_intensities.py nihpd_asym_04.5-18.5_t1w.nii \
           cohort-1/tpl-MNIPediatricAsym_cohort-1_res-1_T1w.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, out = sys.argv[1:3]
im = nb.as_closest_canonical(nb.load(src))
x = im.get_fdata(dtype=np.float64)
slope = x[x > 0].max() / np.iinfo(np.int16).max
data = np.round(x / slope)
if data.min() < np.iinfo(np.int16).min:
    raise SystemExit(
        f'{src}: its minimum, {x.min():g}, is below {np.iinfo(np.int16).min * slope:g}, '
        'the lowest value int16 holds with this slope'
    )
hdr = im.header.copy()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(data.astype(np.int16), im.affine, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.header.set_sform(im.affine, 4)
nii.header.set_qform(im.affine, 4)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)
