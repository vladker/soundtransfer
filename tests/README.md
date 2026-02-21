# SoundTransfer Test Suite

This directory contains the test suite for the SoundTransfer system. The tests cover:

1. All encoding methods (Frequency, Amplitude, Phase, Dual-Tone, Reed-Solomon, Repetition, and Hybrid)
2. Error correction methods
3. WAV file handling
4. Complete transmission process
5. Edge cases and error conditions

## Running Tests

To run the test suite:
```bash
python -m unittest tests/test_soundtransfer.py -v
```

## Test Coverage

The tests include:
- Unit tests for each encoder and decoder
- Integration tests for complete encode/decode cycles  
- Test for error correction methods
- WAV file I/O tests
- Transmission process tests
- Edge case tests (empty data, large data, etc.)

## Current Status

The tests are currently failing due to implementation issues in the encoding/decoding components. These are:
1. Issues with the DTMF-based dual tone implementation
2. Problems with the audio sample generation exceeding the WAV format limits
3. Some decoding logic not properly extracting the original data

These issues need to be addressed in the main soundtransfer.py file.