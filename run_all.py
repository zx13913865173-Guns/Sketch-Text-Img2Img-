"""Run the full reproduction workflow in manuscript order."""

import subprocess
import sys

SCRIPTS = [
    "scripts/01_table1_main_quality.py",
    "scripts/02_cohens_d_global_quality.py",
    "scripts/03_image_level_bootstrap_ci.py",
    "scripts/04_cross_classified_lmm.py",
    "scripts/05_benjamini_hochberg_fdr.py",
    "scripts/06_icc_global_quality.py",
    "scripts/07_clip_interrogator_audit.py",
    "scripts/08_ablation_condition_level.py",
    "scripts/09_multitask_descriptive.py",
    "scripts/10_fig1_workflow_conditions.py",
    "scripts/11_fig2_main_quality_outcomes.py",
    "scripts/12_fig3_ablation_clip_audit.py",
]


def run(script):
    print(f"\n=== Running: {script} ===")
    return subprocess.run([sys.executable, script]).returncode


if __name__ == "__main__":
    failed = [script for script in SCRIPTS if run(script) != 0]
    if failed:
        print("\nSteps that did not complete:")
        for script in failed:
            print(f"  - {script}")
    else:
        print("\nWorkflow complete.")
