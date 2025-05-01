"""Command line entry point for fluxqueue."""

import argparse


def build_parser():
    parser = argparse.ArgumentParser(prog="fluxqueue")
    parser.add_argument("--queue", default="default")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.queue
