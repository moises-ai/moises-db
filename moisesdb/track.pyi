from collections.abc import Collection
from logging import Logger
from os import PathLike
from typing import Any, TypedDict, TypeVar, type_check_only
from typing_extensions import NotRequired

from moisesdb.activity import compute_activity_signal as compute_activity_signal
from moisesdb.defaults import all_stems as all_stems, default_data_path as default_data_path
from moisesdb.utils import load_audio as load_audio, load_json as load_json, save_audio as save_audio
from numpy import floating as floating, generic
from numpy.typing import NDArray as NDArray

_ScalarT = TypeVar("_ScalarT", bound=generic)
_FloatT = TypeVar("_FloatT", bound=floating[Any])

@type_check_only
class _SourceMetadata(TypedDict):
    id: str
    extension: str
    trackType: str
    has_bleed: NotRequired[bool | None]

@type_check_only
class _StemMetadata(TypedDict):
    stemName: str
    tracks: list[_SourceMetadata]

@type_check_only
class _TrackMetadata(TypedDict, total=False):
    artist: str
    song: str
    genre: str
    stems: list[_StemMetadata]

@type_check_only
class _SourceAudio(TypedDict):
    audio: NDArray[floating[Any]]
    sr: int

logger: Logger

class MoisesDBTrack:
    data_path: str | PathLike[Any]
    path: str
    json_data: _TrackMetadata
    sr: int
    provider: str
    id: str
    artist: str
    name: str
    genre: str
    sources: dict[str, dict[str, list[str]]]
    bleedings: dict[str, dict[str, list[bool | None]]]
    def __init__(self, provider: str, track_id: str, data_path: str | PathLike[Any] = ..., sample_rate: int = 44100) -> None: ...
    def _parse_bleeding(self, stems: list[_StemMetadata]) -> dict[str, dict[str, list[bool | None]]]: ...
    def _parse_sources(self, stems: list[_StemMetadata]) -> dict[str, dict[str, list[str]]]: ...
    def stem_sources(self, stem: str) -> dict[str, list[_SourceAudio]]: ...
    def stem_sources_mixture(self, stem: str) -> dict[str, NDArray[floating[Any]]]: ...
    def stem_mixture(self, stem: str) -> NDArray[floating[Any]] | None: ...
    def save_stems(self, path: str | PathLike[Any]) -> None: ...
    def mix_stems(self, mix_map: dict[str, list[str]]) -> dict[str, NDArray[floating[Any]]]: ...
    @property
    def stems(self) -> dict[str, NDArray[floating[Any]]]: ...
    @property
    def audio(self) -> NDArray[floating[Any]]: ...
    @property
    def activity(self) -> dict[str, NDArray[floating[Any]]]: ...

def pad_to_len(source: NDArray[_ScalarT], length: int) -> NDArray[_ScalarT]: ...
def pad_and_mix(sources: Collection[NDArray[_FloatT]]) -> NDArray[_FloatT]: ...
def trim_and_mix(sources: Collection[NDArray[_FloatT]]) -> NDArray[_FloatT]: ...
