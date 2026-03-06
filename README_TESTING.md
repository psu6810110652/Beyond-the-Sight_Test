# คู่มือการทำ Test โปรแกรม Beyond the Sight แบบใช้ข้อมูลจริง (Real Data Testing)

## ภาพรวมการทำ Test

ตามรูปภาพที่กำหนด การทำ Test ประกอบด้วย:

### 1. การแยก Production Code ออกจาก Test Code ✅
- **Production Code**: อยู่ใน `Beyond-the-Sight/` 
  - `characters/player.py` - คลาส Player
  - `settings.py` - การตั้งค่าเกม
  - `main.py` - โปรแกรมหลัก
- **Test Code**: อยู่ใน `tests/`
  - `unit/` - Unit Tests
  - `integration/` - Integration Tests

### 2. การใช้ข้อมูลจริง (Real Data) แทน Mock

#### ข้อมูลจริงที่ใช้ใน Test:
- **ค่าตั้งค่าจาก `settings.py`**: TILE_SIZE, MAP_WIDTH, MAP_HEIGHT, PLAYER_START_X, PLAYER_START_Y, MAX_STAMINA, STAMINA_DRAIN, STAMINA_REGEN, WALK_SPEED, RUN_SPEED
- **ตำแหน่งจริง**: STAR_SPAWN_LOCATIONS, ENEMY_SPAWN_DATA, PLAYER_START_X, PLAYER_START_Y
- **รูปภาพจริง**: PLAYER_IDLE_IMG, PLAYER_WALK_IMG, NPC_IMAGE_LIST, ENEMY_TYPES
- **ไฟล์ข้อมูลจริง**: MAP_FILE, GAME_FONT, ไฟล์เสียงใน assets/sound/

## โครงสร้าง Test Files

### Unit Tests (`tests/unit/`)

#### 1. `test_player_real_data.py`
ทดสอบคลาส Player โดยใช้ข้อมูลจริงจาก settings.py:

```python
# ตัวอย่างการทดสอบด้วยข้อมูลจริง
def test_player_initialization_with_real_settings(self):
    player = Player(self.mock_canvas)
    
    # ตรวจสอบค่าเริ่มต้นจาก settings.py
    assert player.x == (PLAYER_START_X // TILE_SIZE) * TILE_SIZE
    assert player.y == (PLAYER_START_Y // TILE_SIZE) * TILE_SIZE
    assert player.stamina == MAX_STAMINA
    assert player.current_speed == WALK_SPEED
```

**Test Cases ที่สำคัญ:**
- Player initialization ด้วยค่าจาก settings.py
- Movement โดยใช้ TILE_SIZE จริง
- Stamina drain/regeneration ด้วยค่าจาก settings.py
- Map boundaries ด้วย MAP_WIDTH, MAP_HEIGHT
- Collision detection ด้วย TILE_SIZE จริง

#### 2. `test_game_data.py`
ทดสอบข้อมูลและไฟล์จริงของเกม:

```python
# ตัวอย่างการทดสอบไฟล์จริง
def test_player_images_exist(self):
    player_images = [PLAYER_IDLE_IMG, PLAYER_WALK_IMG, ...]
    
    for img_path in player_images:
        full_path = os.path.join('Beyond-the-Sight', img_path)
        assert os.path.exists(full_path), f"Image not found: {full_path}"
```

**Test Cases ที่สำคัญ:**
- ตรวจสอบไฟล์รูปภาพมีอยู่จริง
- ตรวจสอบไฟล์เสียงมีอยู่จริง
- ตรวจสอบค่าตั้งค่าถูกต้อง
- ตรวจสอบตำแหน่ง spawn อยู่ในขอบเขต

### Integration Tests (`tests/integration/`)

#### `test_game_integration.py`
ทดสอบการทำงานร่วมกันของระบบ:

```python
# ตัวอย่างการทดสอบ integration
def test_player_and_npc_interaction(self):
    player = Player(self.canvas, x=PLAYER_START_X, y=PLAYER_START_Y)
    
    # สร้าง NPC จากรูปภาพจริง
    npcs = []
    for i, img_path in enumerate(NPC_IMAGE_LIST[:2]):
        npc = NPC(self.canvas, x, y, img_path)
        npcs.append(npc)
    
    # ทดสอบการชนระหว่าง player และ npc
    collision = player.check_npc_collision(npc.x, npc.y, [npc])
    assert collision == True
```

**Integration Test Cases:**
- Player & NPC interaction
- Player & Reaper interaction  
- Enemy spawn and detection
- Star collection
- Collision system
- Performance testing

## วิธีการรัน Test

### 1. Install Dependencies
```bash
cd tests
pip install -r requirements.txt
```

### 2. Run All Tests
```bash
# จาก root directory
pytest tests/ -v

# จาก tests directory
pytest . -v
```

### 3. Run Specific Test Files
```bash
# Unit tests
pytest tests/unit/ -v

# Integration tests  
pytest tests/integration/ -v

# Specific test file
pytest tests/unit/test_player_real_data.py -v
```

### 4. Run with Coverage
```bash
pytest tests/ --cov=Beyond-the-Sight --cov-report=html
```

## ประโยชน์ของการใช้ข้อมูลจริงใน Test

### ✅ ข้อดี:
1. **ความน่าเชื่อถือสูง**: Test ใช้ข้อมูลจริง ทำให้มั่นใจว่าโปรแกรมทำงานถูกต้อง
2. **ตรวจจับปัญหาจริง**: พบปัญหาที่เกิดจากข้อมูลจริง (ไฟล์หาย, path ผิด, ค่าไม่ถูกต้อง)
3. **ไม่ต้อง maintain mock**: ไม่ต้องอัปเดต mock เมื่อ production code เปลี่ยน
4. **ทดสอบได้ครบถ้วน**: ครอบคลุมกรณีที่ mock ไม่สามารถจำลองได้

### 📊 ความครอบคลุมของ Test:

#### Unit Tests:
- **Player Class**: การเคลื่อนที่, stamina, animation, collision
- **Game Data**: ไฟล์มีอยู่จริง, ค่าตั้งค่าถูกต้อง
- **Configuration**: ขอบเขตแผนที่, ขนาด, ความเร็ว

#### Integration Tests:
- **Entity Interaction**: Player ↔ NPC, Player ↔ Reaper, Player ↔ Enemy
- **Game Systems**: Movement, Collision, Detection, Collection
- **Performance**: การทำงานกับ entity หลายตัว

## ตัวอย่างผลลัพธ์การทำ Test

```
============================= test session starts =============================
collected 45 items

tests/unit/test_player_real_data.py::TestPlayerRealData::test_player_initialization_with_real_settings PASSED
tests/unit/test_player_real_data.py::TestPlayerRealData::test_player_movement_with_real_tile_size PASSED
tests/unit/test_player_real_data.py::TestPlayerRealData::test_stamina_drain_with_real_values PASSED
tests/unit/test_game_data.py::TestGameDataRealFiles::test_map_file_exists PASSED
tests/unit/test_game_data.py::TestGameDataRealFiles::test_player_images_exist PASSED
tests/integration/test_game_integration.py::TestGameIntegration::test_player_and_npc_interaction PASSED
tests/integration/test_game_integration.py::TestGameIntegration::test_enemy_spawn_and_detection PASSED

============================== 45 passed in 2.34s ==============================
```

## การเพิ่ม Test Case ใหม่

เมื่อต้องการเพิ่ม test case ใหม่:

1. **ดูข้อมูลจริงที่มี**: ตรวจสอบ `settings.py` ว่ามีค่าอะไรให้ใช้
2. **สร้าง test ที่ใช้ข้อมูลจริง**: อ้างอิงค่าจาก settings.py โดยตรง
3. **ทดสอบกรณีจริง**: ใช้ตำแหน่ง, ไฟล์, ค่าที่มีอยู่จริงในเกม
4. **ตรวจสอบผลลัพธ์จริง**: ตรวจสอบว่าผลลัพธ์ตรงกับที่คาดหวังจากข้อมูลจริง

## สรุป

การทำ Test แบบใช้ข้อมูลจริงช่วยให้:
- ✅ มั่นใจว่าโปรแกรมทำงานกับข้อมูลจริงได้ถูกต้อง
- ✅ ตรวจจับปัญหาที่เกิดจากไฟล์หรือค่าที่ผิดพลาด
- ✅ ไม่ต้องสร้างและ maintain mock objects
- ✅ Test มีความน่าเชื่อถือและสอดคล้องกับสภาพจริง

นี่คือวิธีการทำ Test โปรแกรม "Beyond the Sight" โดยใช้ข้อมูลจริงตามข้อกำหนดในภาพ! 🎮✅
