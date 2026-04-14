#!/usr/bin/env python3
"""Thin CLI that delegates orchestration to the pipeline controller.
"""
import argparse
from controllers.pipeline_controller import run_pipeline


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--outdir', default='outputs')
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--config', default='config/variation_rules.yaml')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()

    run_pipeline(args.input, args.outdir, args.seed, args.config, args.dry_run)


if __name__ == '__main__':
    main()
