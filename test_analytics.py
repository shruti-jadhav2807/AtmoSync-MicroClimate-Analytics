import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"app"))
from analytics import calculate_risk
def test_low(): assert calculate_risk(20,50)==(0,"LOW")
def test_moderate(): assert calculate_risk(30,70)==(37,"MODERATE")
def test_high(): assert calculate_risk(38,90)==(100,"HIGH")
