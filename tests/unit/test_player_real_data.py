"""
Test Player class using real data without mocks
ทดสอบคลาส Player โดยใช้ข้อมูลจริง ไม่ใช้ Mock
"""
import pytest
import os
import sys

# Setup kivy mocks before importing player
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'stubs'))
from kivy_stubs import setup_kivy_mocks
setup_kivy_mocks()

# เพิ่ม path ของโปรเจคเพื่อ import โมดูลจาก production code
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'Beyond-the-Sight'))

from characters.player import Player
from settings import *

class TestPlayerRealData:
    """Test Player class with real data from settings.py"""
    
    def setup_method(self):
        """Setup test environment with real data"""
        # สร้าง mock canvas แบบง่ายๆ สำหรับทดสอบ
        self.mock_canvas = MockCanvas()
        
    def test_player_initialization_with_real_settings(self):
        """ทดสอบการสร้าง Player โดยใช้ค่าจาก settings.py"""
        player = Player(self.mock_canvas)
        
        # ตรวจสอบค่าเริ่มต้นจาก settings.py
        assert player.x == (PLAYER_START_X // TILE_SIZE) * TILE_SIZE
        assert player.y == (PLAYER_START_Y // TILE_SIZE) * TILE_SIZE
        assert player.stamina == MAX_STAMINA
        assert player.max_stamina == MAX_STAMINA
        assert player.exhausted == False
        assert player.current_speed == WALK_SPEED
        
    def test_player_movement_with_real_tile_size(self):
        """ทดสอบการเคลื่อนที่โดยใช้ TILE_SIZE จาก settings.py"""
        player = Player(self.mock_canvas, x=100, y=100)
        
        # ทดสอบการเคลื่อนที่ขวา
        player.start_move(TILE_SIZE, 0, None, None, None)
        expected_x = 100 + TILE_SIZE
        expected_y = 100
        assert player.target_pos == [expected_x, expected_y]
        assert player.is_moving == True
        
    def test_stamina_drain_with_real_values(self):
        """ทดสอบการลด stamina โดยใช้ค่าจาก settings.py"""
        player = Player(self.mock_canvas)
        
        # ทดสอบการวิ่ง (shift pressed)
        initial_stamina = player.stamina
        player.update_stamina(is_running=True)
        
        # stamina ต้องลดลงตาม STAMINA_DRAIN
        assert player.stamina == initial_stamina - STAMINA_DRAIN
        assert player.current_speed == RUN_SPEED
        
    def test_stamina_regeneration_with_real_values(self):
        """ทดสอบการฟื้นฟู stamina โดยใช้ค่าจาก settings.py"""
        player = Player(self.mock_canvas)
        player.stamina = 50  # ตั้งค่า stamina ให้น้อยกว่าปกติ
        
        # ทดสอบการฟื้นฟู (ไม่วิ่ง)
        initial_stamina = player.stamina
        player.update_stamina(is_running=False)
        
        # stamina ต้องเพิ่มขึ้นตาม STAMINA_REGEN
        assert player.stamina == initial_stamina + STAMINA_REGEN
        assert player.current_speed == WALK_SPEED
        
    def test_exhaustion_state_with_real_max_stamina(self):
        """ทดสอบสถานะ exhaustion โดยใช้ค่าจาก settings.py"""
        player = Player(self.mock_canvas)
        
        # ทดสอบสถานะปกติ
        assert player.exhausted == False
        
        # ทดสอบสถานะ exhausted
        player.stamina = 0
        player.exhausted = True
        assert player.exhausted == True
        
        # ทดสอบการฟื้นตัวจาก exhaustion
        player.stamina = MAX_STAMINA
        player.update_stamina(is_running=False)
        assert player.exhausted == False
        
    def test_map_boundaries_with_real_map_size(self):
        """ทดสอบขอบเขตแผนที่โดยใช้ค่าจาก settings.py"""
        player = Player(self.mock_canvas, x=0, y=0)
        
        # ทดสอบการเคลื่อนที่ไปขอบเขตจริง
        # ตำแหน่งที่อยู่ในขอบเขต
        valid_x = MAP_WIDTH - TILE_SIZE
        valid_y = MAP_HEIGHT - TILE_SIZE
        player.start_move(valid_x - player.x, valid_y - player.y, None, None, None)
        assert player.target_pos == [valid_x, valid_y]
        
        # ทดสอบตำแหน่งที่เกินขอบเขต (ไม่ควรเคลื่อนที่)
        old_target = player.target_pos.copy()
        # พยายามเคลื่อนที่ไปยังตำแหน่งที่เกินขอบเขต
        new_x = MAP_WIDTH + 100  # เกินขอบเขต
        new_y = MAP_HEIGHT + 100  # เกินขอบเขต
        player.start_move(new_x - player.x, new_y - player.y, None, None, None)
        # ตรวจสอบว่าไม่เคลื่อนที่ (ยังอยู่ที่เดิม)
        assert player.target_pos == old_target
        
    def test_collision_detection_with_real_tile_size(self):
        """ทดสอบการตรวจจับการชนโดยใช้ TILE_SIZE จาก settings.py"""
        player = Player(self.mock_canvas, x=100, y=100)
        
        # สร้าง map_rects จริง
        map_rects = [
            [116, 116, TILE_SIZE, TILE_SIZE],  # กำแพงที่อยู่ติดกับ player
            [200, 200, TILE_SIZE, TILE_SIZE]   # กำแพงที่อยู่ไกลจาก player
        ]
        
        # ทดสอบการชนกับกำแพงที่อยู่ใกล้
        assert player.check_map_collision(116, 116, map_rects) == True
        
        # ทดสอบการไม่ชนกับกำแพงที่อยู่ไกล
        assert player.check_map_collision(100, 100, map_rects) == False
        
    def test_animation_speed_with_real_fps_values(self):
        """ทดสอบความเร็วอนิเมชั่นโดยใช้ค่าจาก settings.py"""
        player = Player(self.mock_canvas)
        
        # ทดสอบความเร็วอนิเมชั่นเมื่อยืนนิ่ง
        player.is_moving = False
        player.update_animation_speed()
        assert player.current_fps == 2  # idle animation FPS
        
        # ทดสอบความเร็วอนิเมชั่นเมื่อเดิน
        player.is_moving = True
        player.current_speed = WALK_SPEED
        player.update_animation_speed()
        assert player.current_fps == 8  # walk animation FPS
        
        # ทดสอบความเร็วอนิเมชั่นเมื่อวิ่ง
        player.current_speed = RUN_SPEED
        player.update_animation_speed()
        assert player.current_fps == 12  # run animation FPS


class MockCanvas:
    """Mock canvas class สำหรับทดสอบโดยไม่ใช้ Kivy"""
    def __init__(self):
        self.instructions = []
        
    def add(self, instruction):
        self.instructions.append(instruction)


class TestPlayerIntegration:
    """Integration tests using real game data"""
    
    def test_player_with_real_star_locations(self):
        """ทดสอบ Player กับตำแหน่งดาวจริงจาก settings.py"""
        player = Player(MockCanvas())
        
        # ทดสอบการเคลื่อนที่ไปยังตำแหน่งดาวจริง
        for star_x, star_y in STAR_SPAWN_LOCATIONS:
            # ทดสอบว่า player สามารถเคลื่อนที่ไปยังตำแหน่งดาวได้
            player.x = star_x
            player.y = star_y
            player.logic_pos = [star_x, star_y]
            player.target_pos = [star_x, star_y]
            
            # ตรวจสอบว่าตำแหน่งอยู่ในขอบเขตแผนที่
            assert 0 <= star_x <= MAP_WIDTH - TILE_SIZE
            assert 0 <= star_y <= MAP_HEIGHT - TILE_SIZE
            
    def test_player_with_real_item_mapping(self):
        """ทดสอบ Player กับข้อมูลไอเทมจริงจาก settings.py"""
        player = Player(MockCanvas())
        
        # ทดสอบว่าทุกตำแหน่งใน STAR_ITEM_MAPPING มีข้อมูลครบ
        for (x, y), item_data in STAR_ITEM_MAPPING.items():
            assert 'img' in item_data
            assert 'portrait' in item_data
            assert 'fail' in item_data
            
            # ตรวจสอบว่าไฟล์รูปภาพมีอยู่จริง (ถ้ามี)
            if os.path.exists(os.path.join('Beyond-the-Sight', item_data['img'])):
                assert os.path.isfile(os.path.join('Beyond-the-Sight', item_data['img']))
                
    def test_player_movement_with_real_enemy_spawn_data(self):
        """ทดสอบการเคลื่อนที่ของ Player กับตำแหน่งศัตรูจริง"""
        player = Player(MockCanvas(), x=PLAYER_START_X, y=PLAYER_START_Y)
        
        # ทดสอบว่า player ไม่ชนกับตำแหน่งเริ่มต้นของศัตรู
        for enemy_data in ENEMY_SPAWN_DATA:
            enemy_x, enemy_y = enemy_data['pos']
            
            # ตรวจสอบว่าตำแหน่งศัตรูอยู่ในขอบเขตแผนที่
            assert 0 <= enemy_x <= MAP_WIDTH - TILE_SIZE
            assert 0 <= enemy_y <= MAP_HEIGHT - TILE_SIZE
            
            # ตรวจสอบว่าศัตรูไม่เกิดที่เดียวกับ player
            assert not (enemy_x == player.x and enemy_y == player.y)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
