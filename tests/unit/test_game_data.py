"""
Test game data and configuration using real data files
ทดสอบข้อมูลและการตั้งค่าเกมโดยใช้ไฟล์ข้อมูลจริง
"""
import pytest
import os
import sys
import json

# เพิ่ม path ของโปรเจคเพื่อ import โมดูลจาก production code
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'Beyond-the-Sight'))

from settings import *


class TestGameDataRealFiles:
    """ทดสอบข้อมูลเกมโดยใช้ไฟล์จริง"""
    
    def test_map_file_exists(self):
        """ทดสอบว่าไฟล์แผนที่มีอยู่จริง"""
        map_path = os.path.join('Beyond-the-Sight', MAP_FILE)
        assert os.path.exists(map_path), f"Map file not found: {map_path}"
        assert os.path.isfile(map_path), f"Map path is not a file: {map_path}"
        
    def test_player_images_exist(self):
        """ทดสอบว่าไฟล์รูปภาพ player มีอยู่จริง"""
        player_images = [
            PLAYER_IDLE_IMG,
            PLAYER_WALK_IMG,
            PLAYER_PORTRAIT_IMG,
            PLAYER_S_PORTRAIT_IMG
        ]
        
        for img_path in player_images:
            full_path = os.path.join('Beyond-the-Sight', img_path)
            assert os.path.exists(full_path), f"Player image not found: {full_path}"
            assert os.path.isfile(full_path), f"Player image path is not a file: {full_path}"
            
    def test_npc_images_exist(self):
        """ทดสอบว่าไฟล์รูปภาพ NPC มีอยู่จริง"""
        for img_path in NPC_IMAGE_LIST:
            full_path = os.path.join('Beyond-the-Sight', img_path)
            assert os.path.exists(full_path), f"NPC image not found: {full_path}"
            assert os.path.isfile(full_path), f"NPC image path is not a file: {full_path}"
            
    def test_enemy_images_exist(self):
        """ทดสอบว่าไฟล์รูปภาพศัตรูมีอยู่จริง"""
        for enemy_type, config in ENEMY_TYPES.items():
            for state, data in config.items():
                img_path = data['path']
                full_path = os.path.join('Beyond-the-Sight', img_path)
                assert os.path.exists(full_path), f"Enemy {enemy_type} {state} image not found: {full_path}"
                assert os.path.isfile(full_path), f"Enemy {enemy_type} {state} image path is not a file: {full_path}"
                
    def test_star_item_images_exist(self):
        """ทดสอบว่าไฟล์รูปภาพไอเทมดาวมีอยู่จริง"""
        for (x, y), item_data in STAR_ITEM_MAPPING.items():
            img_path = item_data['img']
            full_path = os.path.join('Beyond-the-Sight', img_path)
            assert os.path.exists(full_path), f"Star item image not found at ({x},{y}): {full_path}"
            assert os.path.isfile(full_path), f"Star item image path is not a file: {full_path}"
            
    def test_sound_files_exist(self):
        """ทดสอบว่าไฟล์เสียงมีอยู่จริง"""
        sound_dirs = [
            'assets/sound/walk',
            'assets/sound/run'
        ]
        
        for sound_dir in sound_dirs:
            full_dir = os.path.join('Beyond-the-Sight', sound_dir)
            if os.path.exists(full_dir):
                files = os.listdir(full_dir)
                assert len(files) > 0, f"No sound files found in: {full_dir}"
                
                # ทดสอบว่ามีไฟล์ .wav อย่างน้อย 1 ไฟล์
                wav_files = [f for f in files if f.endswith('.wav')]
                assert len(wav_files) > 0, f"No .wav files found in: {full_dir}"
                
    def test_font_file_exists(self):
        """ทดสอบว่าไฟล์ฟอนต์มีอยู่จริง"""
        font_path = os.path.join('Beyond-the-Sight', GAME_FONT)
        assert os.path.exists(font_path), f"Font file not found: {font_path}"
        assert os.path.isfile(font_path), f"Font path is not a file: {font_path}"


class TestGameConfiguration:
    """ทดสอบการตั้งค่าเกม"""
    
    def test_window_settings_are_valid(self):
        """ทดสอบค่าการตั้งค่าหน้าต่าง"""
        assert WINDOW_WIDTH > 0, "Window width must be positive"
        assert WINDOW_HEIGHT > 0, "Window height must be positive"
        assert FPS > 0, "FPS must be positive"
        assert isinstance(TITLE, str), "Title must be string"
        assert len(TITLE) > 0, "Title cannot be empty"
        
    def test_map_settings_are_valid(self):
        """ทดสอบค่าการตั้งค่าแผนที่"""
        assert MAP_WIDTH > 0, "Map width must be positive"
        assert MAP_HEIGHT > 0, "Map height must be positive"
        assert MAP_WIDTH > WINDOW_WIDTH, "Map should be larger than window"
        assert MAP_HEIGHT > WINDOW_HEIGHT, "Map should be larger than window"
        
    def test_tile_settings_are_valid(self):
        """ทดสอบค่าการตั้งค่ากระเบื้อง"""
        assert TILE_SIZE > 0, "Tile size must be positive"
        assert WALK_SPEED > 0, "Walk speed must be positive"
        assert RUN_SPEED > WALK_SPEED, "Run speed should be faster than walk speed"
        assert RUN_SPEED % TILE_SIZE == 0, "Run speed should be divisible by tile size"
        
    def test_stamina_settings_are_valid(self):
        """ทดสอบค่าการตั้งค่า stamina"""
        assert MAX_STAMINA > 0, "Max stamina must be positive"
        assert STAMINA_DRAIN > 0, "Stamina drain must be positive"
        assert STAMINA_REGEN > 0, "Stamina regen must be positive"
        assert STAMINA_REGEN < STAMINA_DRAIN, "Regen should be slower than drain"
        
    def test_player_settings_are_valid(self):
        """ทดสอบค่าการตั้งค่า player"""
        assert PLAYER_WIDTH > 0, "Player width must be positive"
        assert PLAYER_HEIGHT > 0, "Player height must be positive"
        assert PLAYER_WIDTH <= TILE_SIZE, "Player width should not exceed tile size"
        assert PLAYER_HEIGHT <= TILE_SIZE, "Player height should not exceed tile size"
        
        # ทดสอบตำแหน่งเริ่มต้น
        assert 0 <= PLAYER_START_X <= MAP_WIDTH - TILE_SIZE, "Player start X should be within map bounds"
        assert 0 <= PLAYER_START_Y <= MAP_HEIGHT - TILE_SIZE, "Player start Y should be within map bounds"
        
    def test_star_spawn_locations_are_valid(self):
        """ทดสอบตำแหน่งการเกิดของดาว"""
        assert len(STAR_SPAWN_LOCATIONS) > 0, "Star spawn locations should not be empty"
        
        for x, y in STAR_SPAWN_LOCATIONS:
            assert 0 <= x <= MAP_WIDTH - TILE_SIZE, f"Star X {x} should be within map bounds"
            assert 0 <= y <= MAP_HEIGHT - TILE_SIZE, f"Star Y {y} should be within map bounds"
            
        # ทดสอบว่าไม่มีตำแหน่งซ้ำกัน
        unique_locations = set(STAR_SPAWN_LOCATIONS)
        assert len(unique_locations) == len(STAR_SPAWN_LOCATIONS), "Star spawn locations should be unique"
        
    def test_star_item_mapping_is_valid(self):
        """ทดสอบการ mapping ของไอเทมดาว"""
        assert len(STAR_ITEM_MAPPING) > 0, "Star item mapping should not be empty"
        
        for (x, y), item_data in STAR_ITEM_MAPPING.items():
            # ทดสอบว่าตำแหน่งอยู่ในรายการ spawn locations
            assert (x, y) in STAR_SPAWN_LOCATIONS, f"Item position ({x},{y}) not in spawn locations"
            
            # ทดสอบว่าข้อมูลครบถ้วน
            assert 'img' in item_data, f"Missing 'img' in item at ({x},{y})"
            assert 'portrait' in item_data, f"Missing 'portrait' in item at ({x},{y})"
            assert 'fail' in item_data, f"Missing 'fail' in item at ({x},{y})"
            assert isinstance(item_data['fail'], bool), f"'fail' should be boolean at ({x},{y})"
            
    def test_npc_settings_are_valid(self):
        """ทดสอบค่าการตั้งค่า NPC"""
        assert NPC_WIDTH > 0, "NPC width must be positive"
        assert NPC_HEIGHT > 0, "NPC height must be positive"
        assert NPC_VISUAL_WIDTH >= NPC_WIDTH, "NPC visual width should be >= hitbox width"
        assert NPC_VISUAL_HEIGHT >= NPC_HEIGHT, "NPC visual height should be >= hitbox height"
        assert NPC_SPEED > 0, "NPC speed must be positive"
        assert len(NPC_IMAGE_LIST) > 0, "NPC image list should not be empty"
        assert NPC_COUNT == len(NPC_IMAGE_LIST), "NPC count should match image list length"
        
    def test_enemy_settings_are_valid(self):
        """ทดสอบค่าการตั้งค่าศัตรู"""
        assert ENEMY_WIDTH > 0, "Enemy width must be positive"
        assert ENEMY_HEIGHT > 0, "Enemy height must be positive"
        assert ENEMY_SPEED > 0, "Enemy speed must be positive"
        assert ENEMY_DETECTION_RADIUS > 0, "Enemy detection radius must be positive"
        
        # ทดสอบข้อมูลประเภทศัตรู
        assert len(ENEMY_TYPES) > 0, "Enemy types should not be empty"
        
        for enemy_type, config in ENEMY_TYPES.items():
            assert 'idle' in config, f"Enemy {enemy_type} missing idle config"
            assert 'walk' in config, f"Enemy {enemy_type} missing walk config"
            
            for state, data in config.items():
                assert 'path' in data, f"Enemy {enemy_type} {state} missing path"
                assert 'cols' in data, f"Enemy {enemy_type} {state} missing cols"
                assert 'rows' in data, f"Enemy {enemy_type} {state} missing rows"
                assert data['cols'] > 0, f"Enemy {enemy_type} {state} cols must be positive"
                assert data['rows'] > 0, f"Enemy {enemy_type} {state} rows must be positive"
                
        # ทดสอบข้อมูลการเกิดของศัตรู
        assert len(ENEMY_SPAWN_DATA) > 0, "Enemy spawn data should not be empty"
        
        for spawn_data in ENEMY_SPAWN_DATA:
            assert 'pos' in spawn_data, "Spawn data missing position"
            assert 'type' in spawn_data, "Spawn data missing type"
            
            x, y = spawn_data['pos']
            assert 0 <= x <= MAP_WIDTH - TILE_SIZE, f"Enemy spawn X {x} should be within map bounds"
            assert 0 <= y <= MAP_HEIGHT - TILE_SIZE, f"Enemy spawn Y {y} should be within map bounds"
            assert spawn_data['type'] in ENEMY_TYPES, f"Enemy type {spawn_data['type']} not defined"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
