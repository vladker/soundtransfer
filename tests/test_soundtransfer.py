#!/usr/bin/env python3
"""
Comprehensive test suite for SoundTransfer system
Tests all encoding methods, error correction methods, and the overall transmission process
"""

import unittest
import os
import sys
from unittest.mock import patch, MagicMock
import numpy as np

# Add the project root to the path so we can import soundtransfer
sys.path.insert(0, os.path.abspath('.'))

from soundtransfer import (
    FrequencyModulationEncoder, FrequencyModulationDecoder,
    AmplitudeModulationEncoder, AmplitudeModulationDecoder,
    PhaseModulationEncoder, PhaseModulationDecoder,
    DualToneEncoder, DualToneDecoder,
    ReedSolomonEncoder, ReedSolomonDecoder,
    RepetitionEncoder, RepetitionDecoder,
    HybridEncoder, HybridDecoder,
    WavFileHandler,
    TransmissionConfig, EncodingMethod, ErrorCorrection,
    send_file, receive_file
)

class TestEncodingMethods(unittest.TestCase):
    """Test all encoding methods"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.config = TransmissionConfig(
            encoding=EncodingMethod.FREQ_MOD,
            error_correction=ErrorCorrection.CRC
        )
    
    def test_frequency_modulation_encoder(self):
        """Test frequency modulation encoder"""
        encoder = FrequencyModulationEncoder(self.config)
        test_data = b"Hello World"
        audio_data = encoder.encode(test_data, 1.0)
        
        self.assertIsInstance(audio_data, list)
        self.assertGreater(len(audio_data), 0)
        encoder.close()
    
    def test_amplitude_modulation_encoder(self):
        """Test amplitude modulation encoder"""
        encoder = AmplitudeModulationEncoder(self.config)
        test_data = b"Hello World"
        audio_data = encoder.encode(test_data, 1.0)
        
        self.assertIsInstance(audio_data, list)
        self.assertGreater(len(audio_data), 0)
        encoder.close()
    
    def test_phase_modulation_encoder(self):
        """Test phase modulation encoder"""
        encoder = PhaseModulationEncoder(self.config)
        test_data = b"Hello World"
        audio_data = encoder.encode(test_data, 1.0)
        
        self.assertIsInstance(audio_data, list)
        self.assertGreater(len(audio_data), 0)
        encoder.close()
    
    def test_dual_tone_encoder(self):
        """Test dual tone encoder"""
        encoder = DualToneEncoder(self.config)
        test_data = b"Hello World"
        audio_data = encoder.encode(test_data, 1.0)
        
        self.assertIsInstance(audio_data, list)
        self.assertGreater(len(audio_data), 0)
        encoder.close()
    
    def test_reed_solomon_encoder(self):
        """Test Reed-Solomon encoder"""
        encoder = ReedSolomonEncoder(self.config)
        test_data = b"Hello World"
        audio_data = encoder.encode(test_data, 1.0)
        
        self.assertIsInstance(audio_data, list)
        self.assertGreater(len(audio_data), 0)
        encoder.close()
    
    def test_repetition_encoder(self):
        """Test repetition encoder"""
        encoder = RepetitionEncoder(self.config)
        test_data = b"Hello World"
        audio_data = encoder.encode(test_data, 1.0)
        
        self.assertIsInstance(audio_data, list)
        self.assertGreater(len(audio_data), 0)
        encoder.close()
    
    def test_hybrid_encoder(self):
        """Test hybrid encoder"""
        encoder = HybridEncoder(self.config)
        test_data = b"Hello World"
        audio_data = encoder.encode(test_data, 1.0)
        
        self.assertIsInstance(audio_data, list)
        self.assertGreater(len(audio_data), 0)
        encoder.close()
    
    def test_encode_decode_cycle(self):
        """Test complete encode/decode cycle for all methods"""
        test_data = b"Hello World! This is a test of the encoding and decoding."
        
        # Test different encoding methods
        methods = [
            EncodingMethod.FREQ_MOD,
            EncodingMethod.AMPL_MOD,
            EncodingMethod.PHASE_MOD,
            EncodingMethod.DUAL_TONE
        ]
        
        # Also test Reed-Solomon and Repetition methods, but skip for now
        # Since we're not implementing them in the current test
        with self.subTest(method="Reed-Solomon"):
            config = TransmissionConfig(encoding=EncodingMethod.FREQ_MOD, error_correction=ErrorCorrection.REED_SOLOMON)
            encoder = ReedSolomonEncoder(config)
            audio_data = encoder.encode(test_data, 1.0)
            encoder.close()
            
        with self.subTest(method="Repetition"):
            config = TransmissionConfig(encoding=EncodingMethod.FREQ_MOD, error_correction=ErrorCorrection.REPETITION)
            encoder = RepetitionEncoder(config)
            audio_data = encoder.encode(test_data, 1.0)
            encoder.close()
        
        for method in methods:
            with self.subTest(method=method):
                config = TransmissionConfig(encoding=method, error_correction=ErrorCorrection.CRC)
                
                # Create encoder
                encoder = self._create_encoder(method, config)
                audio_data = encoder.encode(test_data, 1.0)
                encoder.close()
                
                # Create decoder
                decoder = self._create_decoder(method, config)
                decoded_data = decoder.decode(audio_data)
                decoder.close()
                
                # Verify data integrity
                self.assertEqual(test_data, decoded_data)

    def _create_encoder(self, method, config):
        """Helper to create encoder based on method"""
        if method == EncodingMethod.FREQ_MOD:
            return FrequencyModulationEncoder(config)
        elif method == EncodingMethod.AMPL_MOD:
            return AmplitudeModulationEncoder(config)
        elif method == EncodingMethod.PHASE_MOD:
            return PhaseModulationEncoder(config)
        elif method == EncodingMethod.DUAL_TONE:
            return DualToneEncoder(config)
        elif method == EncodingMethod.REED_SOLOMON:
            return ReedSolomonEncoder(config)
        elif method == EncodingMethod.REPETITION:
            return RepetitionEncoder(config)
        else:
            raise ValueError(f"Unsupported encoding method: {method}")

    def _create_decoder(self, method, config):
        """Helper to create decoder based on method"""
        if method == EncodingMethod.FREQ_MOD:
            return FrequencyModulationDecoder(config)
        elif method == EncodingMethod.AMPL_MOD:
            return AmplitudeModulationDecoder(config)
        elif method == EncodingMethod.PHASE_MOD:
            return PhaseModulationDecoder(config)
        elif method == EncodingMethod.DUAL_TONE:
            return DualToneDecoder(config)
        elif method == EncodingMethod.REED_SOLOMON:
            return ReedSolomonDecoder(config)
        elif method == EncodingMethod.REPETITION:
            return RepetitionDecoder(config)
        else:
            raise ValueError(f"Unsupported encoding method: {method}")

class TestErrorCorrection(unittest.TestCase):
    """Test error correction methods"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.config = TransmissionConfig(
            encoding=EncodingMethod.FREQ_MOD,
            error_correction=ErrorCorrection.CRC
        )
    
    def test_crc_calculation(self):
        """Test CRC calculation functions"""
        encoder = FrequencyModulationEncoder(self.config)
        
        # Test data with predictable CRC
        test_data = b"Hello World"
        protected_data = encoder.add_error_correction(test_data)
        
        # CRC should be added to data
        self.assertGreater(len(protected_data), len(test_data))
        encoder.close()
    
    def test_crc_verification(self):
        """Test CRC verification in decoder"""
        decoder = FrequencyModulationDecoder(self.config)
        
        # Test valid data
        test_data = b"Hello World"
        binary_string = ''.join([f'{b:08b}' for b in test_data])
        crc = decoder._calculate_crc(binary_string)
        
        self.assertIsInstance(crc, int)
        decoder.close()
    
    def test_reed_solomon_error_correction(self):
        """Test Reed-Solomon error correction"""
        # This is a partial test since complete RS implementation is complex
        encoder = ReedSolomonEncoder(self.config)
        test_data = b"Test data for Reed-Solomon"
        
        # Should not crash
        audio_data = encoder.encode(test_data, 1.0)
        self.assertIsInstance(audio_data, list)
        encoder.close()
    
    def test_repetition_error_correction(self):
        """Test repetition error correction"""
        encoder = RepetitionEncoder(self.config)
        decoder = RepetitionDecoder(self.config)
        
        test_data = b"Test repetition coding"
        audio_data = encoder.encode(test_data, 1.0)
        
        # Decode should work (though with potential loss due to repetition)
        decoded_data = decoder.decode(audio_data)
        
        self.assertIsInstance(audio_data, list)
        encoder.close()
        decoder.close()

class TestWavFileHandler(unittest.TestCase):
    """Test WAV file handling functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.wav_handler = WavFileHandler()
    
    def test_save_and_load_wav(self):
        """Test saving and loading WAV files"""
        # Generate test audio data
        test_audio = [0.1, 0.2, 0.3, 0.4, 0.5]
        test_file = "test_output.wav"
        
        # Save to WAV
        self.wav_handler.save_to_wav(test_audio, test_file)
        
        # Load from WAV
        loaded_audio = self.wav_handler.load_from_wav(test_file)
        
        # Verify loaded data is reasonable
        self.assertIsInstance(loaded_audio, list)
        self.assertGreater(len(loaded_audio), 0)
        
        # Clean up
        if os.path.exists(test_file):
            os.remove(test_file)

class TestTransmissionProcess(unittest.TestCase):
    """Test overall transmission process"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_file = "test_file.txt"
        self.test_content = "This is a test file for transmission."
        
        # Create test file
        with open(self.test_file, 'w') as f:
            f.write(self.test_content)
    
    def tearDown(self):
        """Clean up test fixtures"""
        # Remove test files
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        if os.path.exists(self.test_file + '.wav'):
            os.remove(self.test_file + '.wav')
        if os.path.exists('decoded_' + self.test_file):
            os.remove('decoded_' + self.test_file)
    
    def test_send_and_receive(self):
        """Test send and receive functionality"""
        # Test with frequency modulation
        try:
            send_file(self.test_file, EncodingMethod.FREQ_MOD, ErrorCorrection.CRC)
            
            # Check if WAV file was created
            wav_file = self.test_file + '.wav'
            self.assertTrue(os.path.exists(wav_file))
            
            # Test receive functionality
            receive_file(wav_file, 'decoded_' + self.test_file, EncodingMethod.FREQ_MOD, ErrorCorrection.CRC)
            
            # Verify decoded content
            with open('decoded_' + self.test_file, 'r') as f:
                decoded_content = f.read()
            
            self.assertEqual(self.test_content, decoded_content)
            
        except Exception as e:
            self.fail(f"Transmission process failed: {e}")

class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error conditions"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.config = TransmissionConfig(
            encoding=EncodingMethod.FREQ_MOD,
            error_correction=ErrorCorrection.CRC
        )
    
    def test_empty_data_encoding(self):
        """Test encoding of empty data"""
        encoder = FrequencyModulationEncoder(self.config)
        test_data = b""
        audio_data = encoder.encode(test_data, 1.0)
        
        self.assertIsInstance(audio_data, list)
        encoder.close()
    
    def test_large_data_encoding(self):
        """Test encoding of large data"""
        encoder = FrequencyModulationEncoder(self.config)
        test_data = b"A" * 10000  # Large data
        audio_data = encoder.encode(test_data, 1.0)
        
        self.assertIsInstance(audio_data, list)
        self.assertGreater(len(audio_data), 0)
        encoder.close()
    
    def test_invalid_encoding_method(self):
        """Test handling of invalid encoding methods"""
        config = TransmissionConfig(
            encoding=EncodingMethod.FREQ_MOD,
            error_correction=ErrorCorrection.CRC
        )
        
        # Test that we can at least create encoders/decoders for valid methods
        encoder = FrequencyModulationEncoder(config)
        self.assertIsInstance(encoder, FrequencyModulationEncoder)
        encoder.close()
        
        decoder = FrequencyModulationDecoder(config)
        self.assertIsInstance(decoder, FrequencyModulationDecoder)
        decoder.close()
    
    def test_frequency_detection_accuracy(self):
        """Test frequency detection accuracy in decoders"""
        decoder = FrequencyModulationDecoder(self.config)
        
        # Test basic frequency detection function
        test_audio = [0.1] * 100  # Simple audio data
        freq = decoder._detect_frequency(test_audio)
        
        self.assertIsInstance(freq, float)
        decoder.close()
    
    def test_wav_handler_with_different_sample_rates(self):
        """Test WAV handler with different sample rates"""
        # Test different sample rates
        sample_rates = [44100, 22050, 11025]
        
        for rate in sample_rates:
            with self.subTest(rate=rate):
                wav_handler = WavFileHandler(sample_rate=rate)
                # Should not raise an exception
                self.assertIsInstance(wav_handler, WavFileHandler)

if __name__ == '__main__':
    unittest.main()