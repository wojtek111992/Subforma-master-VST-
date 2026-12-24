# SUBFORMA — Open Audio DSP Tools

An independent, early-stage open-source-oriented collection of audio analysis utilities associated with the SUBFORMA project.

> This repository is separate from the private SUBFORMA VST3 application. No proprietary plugin source code, trained AI models, credentials, or commercial assets are included.

## Current functionality

- Analyze uncompressed PCM WAV audio (8-, 16-, 24-, and 32-bit integer samples).
- Report sample rate, channels, duration, sample peak, RMS, and crest factor.
- Run automated unit tests using the Python standard library.

This is an initial implementation, not a finished VST3 plugin or AI mastering system. LUFS, true-peak measurement, spectral analysis, and additional DSP modules are planned but not yet implemented.

## Requirements

Python 3.10+; no third-party packages required.

## Usage

```bash
python -m subforma_dsp.analyze path/to/audio.wav
python -m unittest discover -s tests -v
```

## Important measurement notes

Peak is **sample peak**, not inter-sample true peak. RMS is a linear amplitude measurement converted to dBFS; it is **not LUFS**. Crest factor is calculated as peak dBFS minus RMS dBFS. These values should not be treated as mastering recommendations.

## License and contributions

A license has not yet been selected. Until a license is added, standard copyright restrictions apply; public visibility alone does not grant open-source reuse rights. Contributions should wait until the maintainer selects a license and publishes contribution guidelines.

## Roadmap

1. Decide and publish an OSI-approved license.
2. Add verified loudness and true-peak measurements.
3. Add frequency-domain analysis and reproducible reference fixtures.
4. Introduce CI and documentation for contributors.
