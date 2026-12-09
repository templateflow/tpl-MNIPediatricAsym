"""Copy a probability map of tpl-MNIPediatricAsym with its negative values set to 0.

The MNI's CSF map of the 13.0 to 18.5 years range (nihpd_asym_13.0-18.5_csf.nii) stores its
background one int16 step below 0 (-5.96e-08), and the res-1 copy in TemplateFlow kept that
value in about 6.9 million voxels. This script writes the same float32 data with every value
below 0 set to 0, and keeps the header as it is.

Usage: python clip_probseg.py IN_FILE OUT_FILE
e.g.   python clip_probseg.py old_CSF_probseg.nii.gz \
           cohort-6/tpl-MNIPediatricAsym_cohort-6_res-1_label-CSF_probseg.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, out = sys.argv[1:3]
im = nb.load(src)
if im.get_data_dtype() != np.float32:
    raise SystemExit(f'{src}: expected float32 data, found {im.get_data_dtype()}')
data = np.asanyarray(im.dataobj)
nb.Nifti1Image(np.clip(data, 0, None).astype(np.float32), im.affine, im.header).to_filename(out)
