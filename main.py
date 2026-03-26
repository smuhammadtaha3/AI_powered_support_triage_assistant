import os
import sys
import re, string
import numpy as np
import dataclasses as dtc
import logging
from decision import Decision
from router import route_query

while True:
    query = input("Ask your assistant: ")
    decision = route_query(query)
    print(decision)