# MNI unbiased pediatric atlases, 4.5 to 18.5 years (asymmetric)

Unbiased averages of the T1-weighted, T2-weighted and PD-weighted MRI scans of children and
adolescents, with brain masks and tissue probability maps, one for each of six overlapping age
ranges from 4.5 to 18.5 years, built at the Montreal Neurological Institute (MNI) by Fonov et al.
(2011) from the Objective 1 data of the NIH MRI study of normal brain development (Evans et al.,
2006). The MNI distributes them in asymmetric and left-right symmetric versions
(https://nist.mni.mcgill.ca/pediatric-atlases-4-5-18-5y/; RRID:SCR_008794), and asks users to
cite Fonov et al. (2011) and Fonov et al. (2009).
This template holds the asymmetric versions, which keep the average differences between the left
and right hemispheres; Fonov et al. (2011) recommend them as registration targets for studies
whose main goal is not to compare the two sides.
Their sister templates in TemplateFlow are MNIInfant (birth to 4.5 years) and, for adults, the
ICBM 2009 templates made with the same method (MNI152NLin2009cAsym and its siblings).
Each age range is a cohort of this template, with its own folder (`cohort-<N>/`).

## Participants

The NIH MRI study of normal brain development recruited a sample representative of the U.S.
population in income and race or ethnicity, screened for medical and psychiatric factors, and
scanned it with one protocol at six sites (Evans et al., 2006; Fonov et al., 2011). Of the 433
children it scanned between 4.5 and 18.5 years, Fonov et al. (2011) kept 324, the number the MNI
gives: they used the primary acquisition only, and removed scans that did not follow the protocol
or had severe motion artifacts. The MNI and Fonov et al. (2011) do not give the sex of the
participants, nor their numbers per site or scanner. The scans were acquired at 1.5 T, on Siemens
or General Electric (GE) scanners (Fonov et al., 2011):

- T1w: 3D RF-spoiled gradient echo, sagittal, TR 22 to 25 ms, TE 10 to 11 ms, flip angle 30°,
  1.0 mm slices (Siemens) or 1.1 to 1.5 mm (GE).
- PDw and T2w: 2D dual-contrast fast spin echo, axial, TR 3500 ms, TE 15 to 17 ms and 115 to
  119 ms, 2 mm slices.

| Cohort | Ages (years) | Name | Subjects (Fonov et al., 2011) | MNI files |
|---|---|---|---|---|
| 1 | 4.5 to 18.5 | whole age range | 324 | `nihpd_asym_04.5-18.5_*` |
| 2 | 4.5 to 8.5 | prepuberty | 82 | `nihpd_asym_04.5-08.5_*` |
| 3 | 7.0 to 11.0 | pre- to early puberty | 112 | `nihpd_asym_07.0-11.0_*` |
| 4 | 7.5 to 13.5 | pre- to mid-puberty | 162 | `nihpd_asym_07.5-13.5_*` |
| 5 | 10.0 to 14.0 | early to advanced puberty | 105 | `nihpd_asym_10.0-14.0_*` |
| 6 | 13.0 to 18.5 | postpuberty | 108 | `nihpd_asym_13.0-18.5_*` |

The names follow the MNI's page (cohort 4 as Fonov et al., 2011, write it). Fonov et al. chose the
ranges to capture aspects of brain development related to pubertal status, and describe the last
one as "mid-puberty through post-puberty".

The histories recorded in the MNI's T2w, PDw and tissue probability averages list 323, 81, 113,
162, 104 and 106 scans for cohorts 1 to 6, one scan per child, against the 324, 82, 112, 162, 105
and 108 subjects of Fonov et al. (2011); the histories of the T1w averages and brain masks name
only a list file, so their inputs are not recorded. `tpl-MNIPediatricAsym_cohorts.tsv` lists the
cohorts with their ages and names, and no sample sizes.

The ranges overlap: cohort 1 holds all the children (Fonov et al., 2011), and in the histories
each child of cohort 1 enters one, two or three of the narrower ranges. Fonov et al. (2011) note
that this "should not cause any bias, as the templates are to be used independently".

## Methods

Each scan was corrected for intensity non-uniformity (N3; Sled et al., 1998),
its intensities scaled linearly to the range of the ICBM152 template,
registered linearly (nine parameters) to the ICBM152 stereotaxic space with `mritotal`
(Collins et al., 1994), and brain-masked with BET (Smith, 2002).

The T1w average of the whole age range was then built iteratively, starting from the linear
ICBM152 template: at each iteration, every scan was registered nonlinearly to the current average
with ANIMAL (Collins et al., 1995), and a new average was computed from the registered scans,
with registrations at finer scales as the iterations went on (20 iterations until convergence).
The averages of the five narrower ranges were built the same way, starting from that of the whole
range (Fonov et al., 2011).

The T2w, PDw and tissue probability maps were averaged with the deformations estimated on the
T1w scans. The tissue probability maps (CSF, GM, WM) come from a genetic tissue classification
of each T1w scan (Tohka et al., 2007), followed by a partial volume estimation that used the three
contrasts (Tohka et al., 2004). The histories recorded in the MNI's files show each brain mask as
an average of masks, thresholded at 0.5. The MNI gives the T1w, T2w and PDw averages
"normalized between 0 and 100" (the T2w averages reach 105.3), and the tissue probability maps
between 0 and 1. The averages are in the ICBM152 stereotaxic space.

## Files

The `res-1` files come from the MNI's NIfTI distribution (`nihpd_asym_<range>_nifti.zip`), in
RAS orientation. The first version of `scripts/sanitize.py` (June 2019) stored their brain masks
as uint8 with the MNI's voxels, and their tissue probability maps as float32 with the MNI's values.
The T1w, T2w and PD averages are stored as int16 with a scaling slope (`scl_slope` about 0.003,
`scl_inter` 0; `scripts/rescale_intensities.py`), so they read as the MNI's values within 0.0017.
The MNI distributes 1 mm files only. The `res-2` averages, at 2 mm, are cubic B-spline
interpolations of the MNI's values at the centres of the 2 mm voxels, which fall halfway between
those of the 1 mm grid (`scripts/resample_res2.py`); values below 0 are set to 0. The `res-2`
brain masks and tissue probability maps (June 2019) match a nearest-neighbour resampling and a
linear interpolation of the `res-1` files, with values below 0 set to 0; the tool was not recorded.
Unlike those of MNIInfant, all images carry NIfTI sform and qform codes 4 (MNI152), as the MNI's
files label their sform.

The T1w, T2w and PD averages added to TemplateFlow in June 2019 held only the integer part of the
MNI's values (about 100 distinct intensities, 0.5 lower on average), because that version of
`scripts/sanitize.py` cast them to int16 without their scaling, and the `res-2` averages had been
resampled from them. Both were replaced in December 2026. The `res-1` CSF map of cohort 6 then
also had its background, -5.96e-08 in the MNI's file, set to 0 (`scripts/clip_probseg.py`; see
`CHANGES`).

| Files (in `cohort-<N>/`) | Content |
|---|---|
| `res-1` `T1w`, `T2w`, `PD` | The averages of the age range, at 1 mm (197 × 233 × 189 voxels) |
| `res-1` `desc-brain_mask` | Brain mask |
| `res-1` `label-{CSF,GM,WM}_probseg` | Tissue probability maps |
| `res-2` `T1w`, `T2w`, `PD`, `desc-brain_mask`, `label-{CSF,GM,WM}_probseg` | The same at 2 mm (99 × 117 × 95 voxels), made by TemplateFlow |

## License

The template is distributed under the MNI's copyright notice (`LicenseRef-HPND-MNI`, in `LICENSE`),
as the MNI's page of these atlases gives it.

## References

- Collins DL, Neelin P, Peters TM, Evans AC (1994). Automatic 3D intersubject registration of MR
  volumetric data in standardized Talairach space. J Comput Assist Tomogr 18(2):192-205.
  https://doi.org/10.1097/00004728-199403000-00005
- Collins DL, Holmes CJ, Peters TM, Evans AC (1995). Automatic 3-D model-based neuroanatomical
  segmentation. Hum Brain Mapp 3(3):190-208. https://doi.org/10.1002/hbm.460030304
- Evans AC, Brain Development Cooperative Group (2006). The NIH MRI study of normal brain
  development. NeuroImage 30(1):184-202. https://doi.org/10.1016/j.neuroimage.2005.09.068
- Fonov VS, Evans AC, McKinstry RC, Almli CR, Collins DL (2009). Unbiased nonlinear average
  age-appropriate brain templates from birth to adulthood. NeuroImage 47(S1):S102.
  https://doi.org/10.1016/S1053-8119(09)70884-5
- Fonov V, Evans AC, Botteron K, Almli CR, McKinstry RC, Collins DL (2011). Unbiased average
  age-appropriate atlases for pediatric studies. NeuroImage 54(1):313-327.
  https://doi.org/10.1016/j.neuroimage.2010.07.033
- Sled JG, Zijdenbos AP, Evans AC (1998). A nonparametric method for automatic correction of
  intensity nonuniformity in MRI data. IEEE Trans Med Imaging 17(1):87-97.
  https://doi.org/10.1109/42.668698
- Smith SM (2002). Fast robust automated brain extraction. Hum Brain Mapp 17(3):143-155.
  https://doi.org/10.1002/hbm.10062
- Tohka J, Zijdenbos A, Evans A (2004). Fast and robust parameter estimation for statistical
  partial volume models in brain MRI. NeuroImage 23(1):84-97.
  https://doi.org/10.1016/j.neuroimage.2004.05.007
- Tohka J, Krestyannikov E, Dinov ID, MacKenzie-Graham A, Shattuck DW, Ruotsalainen U, Toga AW
  (2007). Genetic algorithms for finite mixture model based voxel classification in
  neuroimaging. IEEE Trans Med Imaging 26(5):696-711. https://doi.org/10.1109/TMI.2007.895453
