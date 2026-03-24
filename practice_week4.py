import pygame
import sys
import base64
import io
import math

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("충돌 방식 비교")

# 색상
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 150, 255)
WHITE = (255, 255, 255)

font = pygame.font.SysFont(None, 30)

# Base64 데이터 (원본 그대로 사용)
_SWORD = (
    "iVBORw0KGgoAAAANSUhEUgAAAEYAAABGCAYAAABxLuKEAAAAGXRFWHRTb2Z0d2FyZQBBZG9iZSBJbWFn"
    "ZVJlYWR5ccllPAAAAyFpVFh0WE1MOmNvbS5hZG9iZS54bXAAAAAAADw/eHBhY2tldCBiZWdpbj0i77u/"
    "IiBpZD0iVzVNME1wQ2VoaUh6cmVTek5UY3prYzlkIj8+IDx4OnhtcG1ldGEgeG1sbnM6eD0iYWRvYmU6"
    "bnM6bWV0YS8iIHg6eG1wdGs9IkFkb2JlIFhNUCBDb3JlIDUuNS1jMDE0IDc5LjE1MTQ4MSwgMjAxMy8w"
    "My8xMy0xMjowOToxNSAgICAgICAgIj4gPHJkZjpSREYgeG1sbnM6cmRmPSJodHRwOi8vd3d3LnczLm9y"
    "Zy8xOTk5LzAyLzIyLXJkZi1zeW50YXgtbnMjIj4gPHJkZjpEZXNjcmlwdGlvbiByZGY6YWJvdXQ9IiIg"
    "eG1sbnM6eG1wPSJodHRwOi8vbnMuYWRvYmUuY29tL3hhcC8xLjAvIiB4bWxuczp4bXBNTT0iaHR0cDov"
    "L25zLmFkb2JlLmNvbS94YXAvMS4wL21tLyIgeG1sbnM6c3RSZWY9Imh0dHA6Ly9ucy5hZG9iZS5jb20v"
    "eGFwLzEuMC9zVHlwZS9SZXNvdXJjZVJlZiMiIHhtcDpDcmVhdG9yVG9vbD0iQWRvYmUgUGhvdG9zaG9w"
    "IENDIChXaW5kb3dzKSIgeG1wTU06SW5zdGFuY2VJRD0ieG1wLmlpZDo3NUNEOEIwMTczMzQxMUUzQjlD"
    "NUI3NDgxQTNDMkQ3OCIgeG1wTU06RG9jdW1lbnRJRD0ieG1wLmRpZDo3NUNEOEIwMjczMzQxMUUzQjlD"
    "NUI3NDgxQTNDMkQ3OCI+IDx4bXBNTTpEZXJpdmVkRnJvbSBzdFJlZjppbnN0YW5jZUlEPSJ4bXAuaWlk"
    "Ojc1Q0Q4QUZGNzMzNDExRTNCOUM1Qjc0ODFBM0MyRDc4IiBzdFJlZjpkb2N1bWVudElEPSJ4bXAuZGlk"
    "Ojc1Q0Q4QjAwNzMzNDExRTNCOUM1Qjc0ODFBM0MyRDc4Ii8+IDwvcmRmOkRlc2NyaXB0aW9uPiA8L3Jk"
    "ZjpSREY+IDwveDp4bXBtZXRhPiA8P3hwYWNrZXQgZW5kPSJyIj8+OwGVngAAA0NJREFUeNrsnMFqGkEY"
    "x2fWRXuRCH2A+AaxJVBoD90+QU4VSQt6qDWhFyk99BaPPZTUSyHGHlIKRexDdAsVagll8gbmDQwGWs3u"
    "fJ1tbJqiu+6664zOzoAo7mBmf/6///efZQ0GAKTG5MAKjAKjwKwEGIyxr3nfD3fvW+fn6O7zD1/8zF/0"
    "uvVl+YYohRpgmmEvby3DerRlWES3sVvECBtMX7mv+4+KqpTYOG48XbNAIwxM1vo5QGw1/RvDYXbz5acz"
    "kaUkXDE20qoOlCuQCGV+pZK1WCvmx7tn6xcWJeyl4y3IUcw/YjR778XH01gqZmTZtb9QJk48oR3F0nyd"
    "9sxKqOSqNISMzv72VuzAOO3ZRx3WYwXm20Fl67I9zyST7bx5vBcjxfhXArPYauf19rr0YLqNnb3r7Xkm"
    "QsecE5h7++barp0wZ0Oi59aJ/mvXEwvFxvV9lFTtmiXcuhuUmSWFaV3KUuoeVDa82rMP7XHdR3EDAyiC"
    "1sva9/Grh2vSgBmrxQjNhZXhKJkqSQPmzk7jJEI7J5KVEphRfI7fK3wrA0aL5JsGwm+9vPZGiJrhVYdM"
    "6cAkdZ1EUI/yKeb2k7enzGd6oWyXgnyKuWy38/uMcy3Y64reSoOBED6DOfqLAMXMf3IYJAYTLuhhIi2Y"
    "MEGPV7ATBgbj4CUBnP1FjGJgnvQKRHowOg5eShhAfsVsVg7PAgc9iuRXzHgEUAD0eAY7wWCCeAYmIlYo"
    "BEyQoMc72AkFEyzoxUgxQYIe72AnHIyfoCci2IlXjK+gByR2YPwEPRHBTjgYJ+ixJ09FpEYX8QMzNmDi"
    "Fexm3bkpLRiMsRlNOpYMDAJK3P0Fk9iCGQe9/rRjNohVzMJvHGq320X2N0pux5PWIKch+889M2DbV+8P"
    "UzdNjxI8yufz7xfaNTnAz7KH4XZwpKfdVmOI9J+l+JHFMg4FRmAp9dykPxgMcpZlTb0nT9f1fjqdJh6f"
    "udrm6/Uji3K5/JkdN1z2Umaz2XzgsddSpaQ8RoFRYBQYBUaBUWDUUGCWPPm2Wq0N9lT3uSWoFgqFE97J"
    "V8j/dtA0LUMpNdiJe01zgBnOXFVKMdtdTxuEKcHwO1dKj1HmK9n4LcAAwvdMMLRYaKIAAAAASUVORK5C"
    "YII="
)
_ADVENTURER = (
    "iVBORw0KGgoAAAANSUhEUgAAAFAAAABuCAYAAACwYZRwAAAAGXRFWHRTb2Z0d2FyZQBBZG9iZSBJbWFn"
    "ZVJlYWR5ccllPAAAAyZpVFh0WE1MOmNvbS5hZG9iZS54bXAAAAAAADw/eHBhY2tldCBiZWdpbj0i77u/"
    "IiBpZD0iVzVNME1wQ2VoaUh6cmVTek5UY3prYzlkIj8+IDx4OnhtcG1ldGEgeG1sbnM6eD0iYWRvYmU6"
    "bnM6bWV0YS8iIHg6eG1wdGs9IkFkb2JlIFhNUCBDb3JlIDUuNi1jMTM4IDc5LjE1OTgyNCwgMjAxNi8w"
    "OS8xNC0wMTowOTowMSAgICAgICAgIj4gPHJkZjpSREYgeG1sbnM6cmRmPSJodHRwOi8vd3d3LnczLm9y"
    "Zy8xOTk5LzAyLzIyLXJkZi1zeW50YXgtbnMjIj4gPHJkZjpEZXNjcmlwdGlvbiByZGY6YWJvdXQ9IiIg"
    "eG1sbnM6eG1wPSJodHRwOi8vbnMuYWRvYmUuY29tL3hhcC8xLjAvIiB4bWxuczp4bXBNTT0iaHR0cDov"
    "L25zLmFkb2JlLmNvbS94YXAvMS4wL21tLyIgeG1sbnM6c3RSZWY9Imh0dHA6Ly9ucy5hZG9iZS5jb20v"
    "eGFwLzEuMC9zVHlwZS9SZXNvdXJjZVJlZiMiIHhtcDpDcmVhdG9yVG9vbD0iQWRvYmUgUGhvdG9zaG9w"
    "IENDIDIwMTcgKFdpbmRvd3MpIiB4bXBNTTpJbnN0YW5jZUlEPSJ4bXAuaWlkOkY1OUU0OEIzRDczRTEx"
    "RTZCMzU0RUZFNTE3RTE5QjQ2IiB4bXBNTTpEb2N1bWVudElEPSJ4bXAuZGlkOkY1OUU0OEI0RDczRTEx"
    "RTZCMzU0RUZFNTE3RTE5QjQ2Ij4gPHhtcE1NOkRlcml2ZWRGcm9tIHN0UmVmOmluc3RhbmNlSUQ9Inht"
    "cC5paWQ6RjU5RTQ4QjFENzNFMTFFNkIzNTRFRkU1MTdFMTlCNDYiIHN0UmVmOmRvY3VtZW50SUQ9Inht"
    "cC5kaWQ6RjU5RTQ4QjJENzNFMTFFNkIzNTRFRkU1MTdFMTlCNDYiLz4gPC9yZGY6RGVzY3JpcHRpb24+"
    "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"
)

def load_base64_image(data):
    image_data = base64.b64decode(data)
    return pygame.image.load(io.BytesIO(image_data)).convert_alpha()

player_img = load_base64_image(_ADVENTURER)
sword_img = load_base64_image(_SWORD)

player_rect = player_img.get_rect(center=(200, 300))
center_rect = sword_img.get_rect(center=(500, 300))

clock = pygame.time.Clock()

angle = 0
player_angle = 0

# ================= OBB 관련 =================
def get_obb_points(rect, angle):
    w, h = rect.size
    cx, cy = rect.center

    corners = [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]

    rad = math.radians(angle)
    cos_a, sin_a = math.cos(rad), math.sin(rad)

    points = []
    for x, y in corners:
        rx = x*cos_a - y*sin_a
        ry = x*sin_a + y*cos_a
        points.append((cx+rx, cy+ry))
    return points

def dot(a,b): return a[0]*b[0] + a[1]*b[1]

def get_axes(points):
    axes = []
    for i in range(4):
        p1 = points[i]
        p2 = points[(i+1)%4]
        edge = (p2[0]-p1[0], p2[1]-p1[1])
        normal = (-edge[1], edge[0])
        length = math.hypot(*normal)
        axes.append((normal[0]/length, normal[1]/length))
    return axes

def project(points, axis):
    dots = [dot(p, axis) for p in points]
    return min(dots), max(dots)

def sat_collision(p1, p2):
    axes = get_axes(p1) + get_axes(p2)
    for axis in axes:
        min1,max1 = project(p1, axis)
        min2,max2 = project(p2, axis)
        if max1 < min2 or max2 < min1:
            return False
    return True

# ================= 메인 루프 =================
running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # 이동
    if keys[pygame.K_LEFT]: player_rect.x -= 5
    if keys[pygame.K_RIGHT]: player_rect.x += 5
    if keys[pygame.K_UP]: player_rect.y -= 5
    if keys[pygame.K_DOWN]: player_rect.y += 5

    # 플레이어 회전
    if keys[pygame.K_a]: player_angle -= 3
    if keys[pygame.K_d]: player_angle += 3

    # 검 회전 (Z 가속)
    if keys[pygame.K_z]:
        angle += 5
    else:
        angle += 1

    # ================= 1️⃣ Circle =================
    dx = player_rect.centerx - center_rect.centerx
    dy = player_rect.centery - center_rect.centery
    dist_sq = dx*dx + dy*dy
    r_sum = (player_rect.width//2)+(center_rect.width//2)
    circle_hit = dist_sq < r_sum*r_sum

    # ================= 2️⃣ AABB =================
    rotated_player = pygame.transform.rotate(player_img, player_angle)
    player_draw_rect = rotated_player.get_rect(center=player_rect.center)

    rotated_sword = pygame.transform.rotate(sword_img, angle)
    sword_draw_rect = rotated_sword.get_rect(center=center_rect.center)

    aabb_hit = player_draw_rect.colliderect(sword_draw_rect)

    # ================= 3️⃣ OBB =================
    player_points = get_obb_points(player_rect, player_angle)
    sword_points = get_obb_points(center_rect, angle)

    obb_hit = sat_collision(player_points, sword_points)

    # ================= 🔥 배경 =================
    any_collision = circle_hit or aabb_hit or obb_hit
    screen.fill((255, 0, 0) if any_collision else (30, 30, 30))

    # 이미지
    screen.blit(rotated_player, player_draw_rect)
    screen.blit(rotated_sword, sword_draw_rect)

    # 🔵 Circle
    pygame.draw.circle(screen, BLUE, player_rect.center, player_rect.width//2, 2)
    pygame.draw.circle(screen, BLUE, center_rect.center, center_rect.width//2, 2)

    # 🔴 AABB
    pygame.draw.rect(screen, RED, player_draw_rect, 2)
    pygame.draw.rect(screen, RED, sword_draw_rect, 2)

    # 🟢 OBB
    pygame.draw.lines(screen, GREEN, True, player_points, 2)
    pygame.draw.lines(screen, GREEN, True, sword_points, 2)

    # ================= 텍스트 =================
    circle_text = f"Circle: {'HIT' if circle_hit else 'MISS'}"
    aabb_text = f"AABB: {'HIT' if aabb_hit else 'MISS'}"
    obb_text = f"OBB: {'HIT' if obb_hit else 'MISS'}"

    screen.blit(font.render(circle_text, True, WHITE), (10, 10))
    screen.blit(font.render(aabb_text, True, WHITE), (10, 40))
    screen.blit(font.render(obb_text, True, WHITE), (10, 70))

    pygame.display.flip()

pygame.quit()
sys.exit()