"""
Kivy Stubs for Testing
สร้าง mock objects สำหรับทดสอบโดยไม่ต้องติดตั้ง Kivy เต็ม
"""

class MockTexture:
    """Mock texture object"""
    def __init__(self):
        self.width = 128
        self.height = 128

class MockCoreImage:
    """Mock CoreImage for testing"""
    def __init__(self, filename):
        self.filename = filename
        self.texture = MockTexture()

class MockRectangle:
    """Mock Rectangle for testing"""
    def __init__(self, pos=(0, 0), size=(32, 32)):
        self.pos = pos
        self.size = size
        self.texture = None
        self.tex_coords = (0, 0, 1, 0, 1, 1, 0, 1)

class MockColor:
    """Mock Color for testing"""
    def __init__(self, r=1, g=1, b=1, a=1):
        self.r = r
        self.g = g
        self.b = b
        self.a = a

class MockInstructionGroup:
    """Mock InstructionGroup for testing"""
    def __init__(self):
        self.instructions = []
    
    def add(self, instruction):
        self.instructions.append(instruction)

class MockSound:
    """Mock Sound for testing"""
    def __init__(self):
        self.volume = 1.0
    
    def play(self):
        pass

class MockSoundLoader:
    """Mock SoundLoader for testing"""
    @staticmethod
    def load(filename):
        return MockSound()

class MockClock:
    """Mock Clock for testing"""
    @staticmethod
    def schedule_interval(callback, interval):
        return MockScheduleEvent()

class MockScheduleEvent:
    """Mock schedule event"""
    def cancel(self):
        pass

# Mock modules
import sys
from unittest.mock import Mock

def setup_kivy_mocks():
    """Setup kivy mocks for testing"""
    # Mock kivy.graphics
    graphics_mock = Mock()
    graphics_mock.Rectangle = MockRectangle
    graphics_mock.Color = MockColor
    graphics_mock.InstructionGroup = MockInstructionGroup
    
    # Mock kivy.core.image
    core_image_mock = Mock()
    core_image_mock.Image = MockCoreImage
    core_image_mock.CoreImage = MockCoreImage
    
    # Mock kivy.clock
    clock_mock = Mock()
    clock_mock.Clock = MockClock
    
    # Mock kivy.core.audio
    audio_mock = Mock()
    audio_mock.SoundLoader = MockSoundLoader
    
    # Add to sys.modules
    sys.modules['kivy'] = Mock()
    sys.modules['kivy.graphics'] = graphics_mock
    sys.modules['kivy.graphics.rectangle'] = Mock()
    sys.modules['kivy.graphics.color'] = Mock()
    sys.modules['kivy.graphics.instructions'] = Mock()
    sys.modules['kivy.core'] = Mock()
    sys.modules['kivy.core.image'] = core_image_mock
    sys.modules['kivy.core.audio'] = audio_mock
    sys.modules['kivy.clock'] = clock_mock
