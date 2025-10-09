"""Command line entry point for fluxqueue."""

import argparse


def build_parser():
    parser = argparse.ArgumentParser(prog="fluxqueue")
    sub = parser.add_subparsers(dest="command", required=True)
    put = sub.add_parser("put")
    put.add_argument("payload")
    sub.add_parser("drain")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.command
