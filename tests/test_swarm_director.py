"""Test swarm director."""
import pytest
from core.swarm_director import SwarmDirector

def test_director_init():
    director = SwarmDirector(consent=True, mode="dryrun")
    assert director.mode == "dryrun"
    assert director.roster is not None
