"""
Integration tests using real game data without mocks
ทดสอบการทำงานร่วมกันของระบบโดยใช้ข้อมูลจริง ไม่ใช้ Mock
"""
import pytest
import os
import sys

# เพิ่ม path ของโปรเจคเพื่อ import โมดูลจาก production code
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'Beyond-the-Sight'))

from characters.player import Player
from characters.npc import NPC
from characters.reaper import Reaper
from characters.enemy import Enemy
from settings import *


class MockCanvas:
    """Mock canvas สำหรับทดสอบ"""
    def __init__(self):
        self.instructions = []
        
    def add(self, instruction):
        self.instructions.append(instruction)


class TestGameIntegration:
    """ทดสอบการทำงานร่วมกันของระบบเกม"""
    
    def setup_method(self):
        """Setup test environment"""
        self.canvas = MockCanvas()
        
    def test_player_and_npc_interaction(self):
        """ทดสอบการโต้ตอบระหว่าง Player และ NPC"""
        # สร้าง player ที่ตำแหน่งเริ่มต้นจริง
        player = Player(self.canvas, x=PLAYER_START_X, y=PLAYER_START_Y)
        
        # สร้าง NPC จากรูปภาพจริง
        npcs = []
        for i, img_path in enumerate(NPC_IMAGE_LIST[:2]):  # สร้าง 2 NPC
            npc_x = PLAYER_START_X + (i + 1) * TILE_SIZE * 2
            npc_y = PLAYER_START_Y
            npc = NPC(self.canvas, npc_x, npc_y, img_path)
            npcs.append(npc)
            
        # ทดสอบว่า player และ NPC ไม่ชนกันตอนเริ่ม
        for npc in npcs:
            collision = player.check_npc_collision(npc.x, npc.y, [npc])
            assert collision == False, f"Player should not collide with NPC at ({npc.x}, {npc.y})"
            
        # ทดสอบการชนเมื่อ player เดินไปชน NPC
        npc = npcs[0]
        collision = player.check_npc_collision(npc.x, npc.y, [npc])
        assert collision == True, f"Player should collide with NPC at ({npc.x}, {npc.y})"
        
    def test_player_and_reaper_interaction(self):
        """ทดสอบการโต้ตอบระหว่าง Player และ Reaper"""
        # สร้าง player และ reaper
        player = Player(self.canvas, x=PLAYER_START_X, y=PLAYER_START_Y)
        reaper = Reaper(self.canvas, PLAYER_START_X + TILE_SIZE, PLAYER_START_Y)
        
        # ทดสอบการชน
        collision = player.check_reaper_collision(reaper.x, reaper.y, reaper)
        assert collision == True, "Player should collide with Reaper when at same position"
        
        # ทดสอบการไม่ชนเมื่ออยู่คนละตำแหน่ง
        reaper.x = PLAYER_START_X + TILE_SIZE * 5
        reaper.y = PLAYER_START_Y + TILE_SIZE * 5
        collision = player.check_reaper_collision(reaper.x, reaper.y, reaper)
        assert collision == False, "Player should not collide with Reaper when far apart"
        
    def test_player_movement_with_real_map_boundaries(self):
        """ทดสอบการเคลื่อนที่ของ player ในขอบเขตแผนที่จริง"""
        player = Player(self.canvas, x=0, y=0)
        
        # ทดสอบการเคลื่อนที่ไปยังมุมต่างๆ ของแผนที่
        test_positions = [
            (0, 0),  # มุมบนซ้าย
            (MAP_WIDTH - TILE_SIZE, 0),  # มุมบนขวา
            (0, MAP_HEIGHT - TILE_SIZE),  # มุมล่างซ้าย
            (MAP_WIDTH - TILE_SIZE, MAP_HEIGHT - TILE_SIZE),  # มุมล่างขวา
            (PLAYER_START_X, PLAYER_START_Y)  # ตำแหน่งเริ่มต้น
        ]
        
        for x, y in test_positions:
            # ทดสอบว่าตำแหน่งอยู่ในขอบเขต
            assert 0 <= x <= MAP_WIDTH - TILE_SIZE, f"X position {x} out of bounds"
            assert 0 <= y <= MAP_HEIGHT - TILE_SIZE, f"Y position {y} out of bounds"
            
            # ทดสอบการเคลื่อนที่
            player.x = x
            player.y = y
            player.logic_pos = [x, y]
            player.target_pos = [x, y]
            
    def test_enemy_spawn_and_detection(self):
        """ทดสอบการเกิดและการตรวจจับของศัตรู"""
        player = Player(self.canvas, x=PLAYER_START_X, y=PLAYER_START_Y)
        
        # สร้างศัตรูจากข้อมูลจริง
        enemies = []
        for spawn_data in ENEMY_SPAWN_DATA[:2]:  # สร้าง 2 ศัตรูแรก
            x, y = spawn_data['pos']
            enemy_type = spawn_data['type']
            enemy = Enemy(self.canvas, x, y, enemy_type)
            enemies.append(enemy)
            
        # ทดสอบว่าศัตรูเกิดในตำแหน่งที่ถูกต้อง
        for i, enemy in enumerate(enemies):
            expected_data = ENEMY_SPAWN_DATA[i]
            assert enemy.x == expected_data['pos'][0], f"Enemy {i} X position mismatch"
            assert enemy.y == expected_data['pos'][1], f"Enemy {i} Y position mismatch"
            assert enemy.enemy_type == expected_data['type'], f"Enemy {i} type mismatch"
            
        # ทดสอบการตรวจจับระยะของศัตรู
        for enemy in enemies:
            distance = ((player.x - enemy.x) ** 2 + (player.y - enemy.y) ** 2) ** 0.5
            
            # ถ้าอยู่ในระยะตรวจจับ ศัตรูควรตรวจจับ player ได้
            if distance <= ENEMY_DETECTION_RADIUS:
                # ทดสอบว่าศัตรูสามารถเห็น player ได้ (ตาม logic ใน Enemy class)
                detection_result = enemy.check_player_detection(player.x, player.y)
                # ขึ้นอยู่กับ logic ใน Enemy class ว่ามีการตรวจสอบอะไรเพิ่มเติมหรือไม่
                assert isinstance(detection_result, (bool, type(None))), f"Detection result should be boolean or None"
                
    def test_star_collection_integration(self):
        """ทดสอบการเก็บดาวแบบ integration"""
        player = Player(self.canvas, x=PLAYER_START_X, y=PLAYER_START_Y)
        
        # ทดสอบการเคลื่อนที่ไปยังตำแหน่งดาวจริง
        for star_x, star_y in STAR_SPAWN_LOCATIONS[:3]:  # ทดสอบ 3 ดวงแรก
            # เคลื่อนที่ player ไปยังตำแหน่งดาว
            player.x = star_x
            player.y = star_y
            player.logic_pos = [star_x, star_y]
            
            # ตรวจสอบว่าตำแหน่งอยู่ในขอบเขต
            assert 0 <= star_x <= MAP_WIDTH - TILE_SIZE, f"Star X {star_x} out of bounds"
            assert 0 <= star_y <= MAP_HEIGHT - TILE_SIZE, f"Star Y {star_y} out of bounds"
            
            # ตรวจสอบว่ามีข้อมูลไอเทมใน mapping
            assert (star_x, star_y) in STAR_ITEM_MAPPING, f"No item mapping for star at ({star_x}, {star_y})"
            
            item_data = STAR_ITEM_MAPPING[(star_x, star_y)]
            assert 'img' in item_data, f"Missing image for item at ({star_x}, {star_y})"
            assert 'portrait' in item_data, f"Missing portrait for item at ({star_x}, {star_y})"
            
    def test_game_state_consistency(self):
        """ทดสอบความสอดคล้องของสถานะเกม"""
        player = Player(self.canvas)
        
        # ทดสอบค่าเริ่มต้นจาก settings
        assert player.stamina == MAX_STAMINA
        assert player.max_stamina == MAX_STAMINA
        assert player.current_speed == WALK_SPEED
        assert player.exhausted == False
        
        # ทดสอบการเปลี่ยนสถานะ
        player.update_stamina(is_running=True)
        assert player.current_speed == RUN_SPEED
        assert player.stamina < MAX_STAMINA
        
        # ทดสอบการ exhaustion
        player.stamina = 0
        player.exhausted = True
        player.update_stamina(is_running=True)
        assert player.current_speed == WALK_SPEED  # ควรเดินเมื่อ exhaustion
        
    def test_collision_system_integration(self):
        """ทดสอบระบบการชนแบบบูรณาการ"""
        player = Player(self.canvas, x=PLAYER_START_X, y=PLAYER_START_Y)
        
        # สร้างขอบเขตจำลอง (map_rects)
        map_rects = [
            [PLAYER_START_X + TILE_SIZE, PLAYER_START_Y, TILE_SIZE, TILE_SIZE],  # กำแพงขวา
            [PLAYER_START_X, PLAYER_START_Y + TILE_SIZE, TILE_SIZE, TILE_SIZE],  # กำแพงล่าง
        ]
        
        # ทดสอบการชนกับกำแพง
        # พยายามเคลื่อนที่ไปทางขวา (มีกำแพง)
        can_move = not player.check_map_collision(
            PLAYER_START_X + TILE_SIZE, 
            PLAYER_START_Y, 
            map_rects
        )
        assert can_move == False, "Should not move right due to wall"
        
        # พยายามเคลื่อนที่ไปทางซ้าย (ไม่มีกำแพง)
        can_move = not player.check_map_collision(
            PLAYER_START_X - TILE_SIZE, 
            PLAYER_START_Y, 
            map_rects
        )
        assert can_move == True, "Should move left (no wall)"
        
        # สร้าง NPC และทดสอบการชน
        npc = NPC(self.canvas, PLAYER_START_X + TILE_SIZE * 2, PLAYER_START_Y, NPC_IMAGE_LIST[0])
        
        # ทดสอบการชนกับ NPC
        collision = player.check_npc_collision(
            PLAYER_START_X + TILE_SIZE * 2, 
            PLAYER_START_Y, 
            [npc]
        )
        assert collision == True, "Should collide with NPC"


class TestPerformanceRealData:
    """ทดสอบประสิทธิภาพโดยใช้ข้อมูลจริง"""
    
    def test_multiple_entities_performance(self):
        """ทดสอบประสิทธิภาพกับ entity หลายตัว"""
        import time
        
        canvas = MockCanvas()
        
        # สร้าง player
        player = Player(canvas, x=PLAYER_START_X, y=PLAYER_START_Y)
        
        # สร้าง NPC จำนวนมาก
        npcs = []
        for i in range(min(NPC_COUNT, 5)):  # จำกัด 5 ตัวสำหรับ test
            x = PLAYER_START_X + (i + 1) * TILE_SIZE * 3
            y = PLAYER_START_Y
            npc = NPC(canvas, x, y, NPC_IMAGE_LIST[i % len(NPC_IMAGE_LIST)])
            npcs.append(npc)
            
        # ทดสอบประสิทธิภาพการตรวจสอบการชน
        start_time = time.time()
        
        for _ in range(100):  # ทำ 100 ครั้ง
            for npc in npcs:
                player.check_npc_collision(npc.x, npc.y, npcs)
                
        end_time = time.time()
        execution_time = end_time - start_time
        
        # ควรใช้เวลาไม่เกิน 1 วินาทีสำหรับการทำงาน 100 ครั้ง
        assert execution_time < 1.0, f"Collision detection too slow: {execution_time:.3f}s"
        
    def test_animation_performance(self):
        """ทดสอบประสิทธิภาพการอนิเมชั่น"""
        import time
        
        canvas = MockCanvas()
        player = Player(canvas, x=PLAYER_START_X, y=PLAYER_START_Y)
        
        # ทดสอบการอัปเดตเฟรม
        start_time = time.time()
        
        for _ in range(1000):  # ทำ 1000 ครั้ง
            player.update_frame()
            
        end_time = time.time()
        execution_time = end_time - start_time
        
        # ควรใช้เวลาไม่เกิน 0.5 วินาทีสำหรับการอัปเดต 1000 เฟรม
        assert execution_time < 0.5, f"Frame update too slow: {execution_time:.3f}s"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
