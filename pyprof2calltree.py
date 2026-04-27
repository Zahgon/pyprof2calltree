"""pyprof2calltree: profiling output which is readable by kcachegrind

This script can either take raw cProfile.Profile.getstats() log entries or
take a previously recorded instance of the pstats.Stats class.
"""
from __future__ import unicode_literals
import argparse
import cProfile
import errno
import io
import os
import pstats
import subprocess
import sys
import tempfile
from collections import defaultdict
__all__ = ['convert', 'visualize', 'CalltreeConverter']

class Scale(object):

    def __init__(self, unit):
        pass

class Code(object):

    def __init__(self, filename, firstlineno, name):
        pass

    def __repr__(self):
        pass

class Entry(object):

    def __init__(self, code, callcount, reccallcount, inlinetime, totaltime, calls):
        pass

    def __repr__(self):
        pass

class Subentry(object):

    def __init__(self, code, callcount, reccallcount, inlinetime, totaltime):
        pass

    def __repr__(self):
        pass

def is_basestring(s):
    pass

def pstats2entries(data):
    pass

def is_installed(prog):
    pass

def _entry_sort_key(entry):
    pass
KCACHEGRIND_EXECUTABLES = ['kcachegrind', 'qcachegrind']

class CalltreeConverter(object):
    """Convert raw cProfile or pstats data to the calltree format"""

    def __init__(self, profiling_data, scale=None):
        pass

    def _populate_code_by_position(self):
        pass

    def _add_code_by_position(self, code):
        pass

    def munged_function_name(self, code):
        pass

    def output(self, out_file):
        pass

    def visualize(self):
        pass

    def _output_summary(self):
        pass

    def _output_entry(self, entry):
        pass

    def _output_subentry(self, lineno, code, callcount, totaltime):
        pass

def main():
    pass

def visualize(profiling_data):
    pass

def convert(profiling_data, outputfile):
    pass
if __name__ == '__main__':
    sys.exit(main())
