"""Expose the emotion detector as a package-level function."""

from .emotion_detection import emotion_detector

__all__ = ["emotion_detector"]
