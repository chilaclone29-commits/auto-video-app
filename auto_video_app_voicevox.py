import logging
import random

class LogManager:
    def __init__(self):
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)

    def log_info(self, message):
        self.logger.info(message)

    def log_error(self, message):
        self.logger.error(message)

class CharacterSettings:
    def __init__(self, name, voice_type, speed):
        self.name = name
        self.voice_type = voice_type
        self.speed = speed

    def display_settings(self):
        return f"Character: {self.name}, Voice Type: {self.voice_type}, Speed: {self.speed}"

class VideoRenderer:
    def __init__(self):
        self.effects = ['fade', 'zoom', 'slide', 'rotate']

    def render_video(self, effect):
        if effect not in self.effects:
            raise ValueError(f"Effect '{effect}' not supported.")
        return f"Rendering video with {effect} effect."

    def random_effect(self):
        return random.choice(self.effects)

# Example usage
if __name__ == '__main__':
    log_manager = LogManager()
    log_manager.log_info('Application started.')

    character = CharacterSettings('VoiceVox', 'female', 1.0)
    log_manager.log_info(character.display_settings())

    renderer = VideoRenderer()
    effect = renderer.random_effect()
    log_manager.log_info(renderer.render_video(effect))
