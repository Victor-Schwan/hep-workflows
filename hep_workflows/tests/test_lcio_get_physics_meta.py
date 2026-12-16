"""Lookup of the lcio_get_physics_meta binary used to index LCIO files, and parsing of its output"""

from pathlib import Path

import pytest

from hep_workflows.utils.ProcessIndex import find_lcio_get_physics_meta, per_line


def make_executable(directory:Path)->Path:
    directory.mkdir(parents=True)
    binary = directory / 'lcio_get_physics_meta'
    binary.write_text('#!/bin/sh\n')
    binary.chmod(0o755)
    return binary


@pytest.fixture
def no_binary(monkeypatch, tmp_path):
    monkeypatch.setenv('PATH', str(tmp_path / 'empty'))
    monkeypatch.delenv('REPO_ROOT', raising=False)


def test_not_found(no_binary):
    assert find_lcio_get_physics_meta() is None


def test_found_on_path(no_binary, monkeypatch, tmp_path):
    binary = make_executable(tmp_path / 'bin')
    monkeypatch.setenv('PATH', str(binary.parent))
    assert find_lcio_get_physics_meta() == str(binary)


def test_found_in_repo_root(no_binary, monkeypatch, tmp_path):
    binary = make_executable(tmp_path / 'repo' / 'source' / 'bin')
    monkeypatch.setenv('REPO_ROOT', str(tmp_path / 'repo'))
    assert find_lcio_get_physics_meta() == str(binary)


def test_path_before_repo_root(no_binary, monkeypatch, tmp_path):
    on_path = make_executable(tmp_path / 'bin')
    make_executable(tmp_path / 'repo' / 'source' / 'bin')
    monkeypatch.setenv('PATH', str(on_path.parent))
    monkeypatch.setenv('REPO_ROOT', str(tmp_path / 'repo'))
    assert find_lcio_get_physics_meta() == str(on_path)


def test_per_line():
    meta = per_line('ae1z_h0,10000,1,0,0,0,-1,5.97527504,0.192917377,1,MCParticlesSkimmed')
    assert (meta.process, meta.nEvtSum, meta.run, meta.process_id, meta.mcp_col_name) == \
        ('ae1z_h0', 10000, 1, 1, 'MCParticlesSkimmed')
    assert (meta.beamPol1Alt, meta.beamPol2Alt) == (0., -1.)
    assert meta.crossSection == pytest.approx(5.97527504, rel=1e-9)
