# SoundTransfer System

SoundTransfer is a system for transmitting files between two computers using only audio channels (speakers and microphones).

## Key Features

- Multiple encoding schemes: frequency-based, amplitude-based, and phase-based
- Robust error correction: CRC, Reed-Solomon, and repetition coding
- Environment adaptation: handles speaker/microphone distortions
- Progress tracking and verification

## Issue Fixed

**Problem**: Audio files that were generated contained no actual data, causing empty file receiption after transmission.

**Root Cause**: The frequency detection in the decoder was broken and couldn't properly identify transmitted audio signals.

**Solution**: Improved the frequency detection algorithm to properly identify and decode frequency-modulated audio signals.

## Implementation Components

1. Encoder - Converts binary data to audio signal
2. Audio Generator - Creates sound waveforms
3. Player - Outputs audio via speakers
4. Recorder - Captures audio from microphone
5. Signal Processor - Extracts data from audio
6. Error Corrector - Fixes transmission errors
7. Decoder - Reconstructs original file

## Prerequisites

- Python 3.6 or higher
- Required Python packages (install with `pip install -r requirements.txt` or manually):
  - numpy
  - scipy
  - pyaudio

## Usage

### Sending a File

To send a file, use the send command:

```bash
python soundtransfer.py send <file_path> [--encoding ENCODING_METHOD] [--error-correction ERROR_CORRECTION_METHOD] [--duration DURATION]
```

Arguments:
- `file_path`: Path to the file you want to send
- `--encoding`: Encoding method to use (frequency_modulation, amplitude_modulation, phase_modulation, dual_tone) [default: frequency_modulation]
- `--error-correction`: Error correction method to use (crc, reed_solomon, repetition, hybrid) [default: crc]
- `--duration`: Expected transmission duration in seconds [default: 10.0]

### Receiving a File

To receive a file, use the receive command:

```bash
python soundtransfer.py receive <input_wav> <output_path> [--encoding ENCODING_METHOD] [--error-correction ERROR_CORRECTION_METHOD]
```

Arguments:
- `input_wav`: Path to the WAV file containing the encoded audio
- `output_path`: Path where the received file will be saved
- `--encoding`: Encoding method used for transmission (frequency_modulation, amplitude_modulation, phase_modulation, dual_tone) [default: frequency_modulation]
- `--error-correction`: Error correction method used for transmission (crc, reed_solomon, repetition, hybrid) [default: crc]

## Examples

Send a file using frequency modulation with CRC error correction:
```bash
python soundtransfer.py send document.txt --encoding frequency_modulation --error-correction crc
```

Receive a file:
```bash
python soundtransfer.py receive transmitted.wav received.txt --encoding frequency_modulation --error-correction crc
```

## How It Works

1. The sender reads the file and applies the selected encoding method
2. The encoded data is converted to audio signals and saved as a WAV file
3. The audio file can be played through speakers (or transmitted via physical audio connection)
4. The receiver captures the audio through a microphone and decodes it back to the original file

## Supported Encoding Methods

- **frequency_modulation**: Uses different frequencies to represent 0s and 1s
- **amplitude_modulation**: Uses different amplitudes to represent 0s and 1s
- **phase_modulation**: Uses different phases to represent 0s and 1s
- **dual_tone**: Uses dual-tone signaling similar to DTMF

## Supported Error Correction Methods

- **crc**: Cyclic Redundancy Check
- **reed_solomon**: Reed-Solomon error correction
- **repetition**: Repetition coding
- **hybrid**: Combined error correction techniques

## Audio Output

The system outputs audio via WAV files that can be played through speakers to transmit data. The audio is designed to be audible to humans, though it's primarily intended for machine-to-machine communication over audio channels.

## Audio Input (Reception)

For reception, audio must be captured from a microphone connected to the receiving computer. The system will decode the audio back to the original file data.