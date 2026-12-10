
import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 1000, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("RECEIPT PANIC!")
clock = pygame.time.Clock()

WHITE = (245, 245, 240)
BLACK = (30, 32, 40)
GREEN = (90, 190, 110)
RED = (220, 75, 75)
YELLOW = (255, 210, 80)
BLUE = (85, 155, 220)
PINK = (240, 140, 170)
BROWN = (140, 95, 65)
DARK = (45, 48, 60)
GRAY = (150, 155, 165)

font = pygame.font.SysFont("Arial", 20, bold=True)
small = pygame.font.SysFont("Arial", 15)
big = pygame.font.SysFont("Arial", 52, bold=True)

PLAYER_SPEED = 230
SHIFT_LENGTH = 180

class Player:
    def __init__(self):
        self.x = 500
        self.y = 520
        self.speed = PLAYER_SPEED
        self.rect = pygame.Rect(0, 0, 30, 42)
        self.slip_timer = 0

    def update(self, dt, keys, cat_active):
        if self.slip_timer > 0:
            self.slip_timer = max(0, self.slip_timer - dt)
        dx = 0
        dy = 0

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += 1
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += 1

        if self.slip_timer > 0:
            dx *= 0.25
            dy *= 0.25

        if dx and dy:
            dx *= 0.707
            dy *= 0.707

        self.x += dx * self.speed * dt
        self.y += dy * self.speed * dt

        self.x = max(25, min(WIDTH - 25, self.x))
        self.y = max(115, min(HEIGHT - 75, self.y))

        self.rect.center = (int(self.x), int(self.y))

    def draw(self):
        pygame.draw.ellipse(screen, (35, 35, 45),
                            (self.x - 15, self.y + 12, 30, 12))
        pygame.draw.rect(screen, BLUE,
                         (self.x - 12, self.y - 5, 24, 28),
                         border_radius=5)
        pygame.draw.circle(screen, (240, 190, 145),
                           (int(self.x), int(self.y) - 14), 13)
        pygame.draw.rect(screen, DARK,
                         (self.x - 13, self.y - 27, 26, 7),
                         border_radius=3)


class Customer:
    def __init__(self, customer_id, difficulty):
        self.id = customer_id
        self.x = random.randint(735, 900)
        self.y = random.randint(125, 175)
        self.patience = max(18, 55 - difficulty * 2)
        self.max_patience = self.patience
        self.color = random.choice([
            (220, 140, 100),
            (100, 160, 210),
            (180, 130, 190),
            (220, 180, 100),
            (110, 180, 150)
        ])
        self.complaint_timer = 0

    def update(self, dt):
        self.patience -= dt
        self.complaint_timer += dt

    def draw(self):
        pygame.draw.circle(screen, self.color,
                           (self.x, self.y), 22)

        pygame.draw.circle(screen, (240, 195, 155),
                           (self.x, self.y - 24), 14)

        pygame.draw.circle(screen, BLACK,
                           (self.x - 5, self.y - 26), 2)
        pygame.draw.circle(screen, BLACK,
                           (self.x + 5, self.y - 26), 2)

        bar_width = 55
        ratio = max(0, self.patience / self.max_patience)

        pygame.draw.rect(screen, DARK,
                         (self.x - 28, self.y + 29, bar_width, 7))
        pygame.draw.rect(screen, GREEN if ratio > 0.4 else RED,
                         (self.x - 28, self.y + 29,
                          bar_width * ratio, 7))

        if ratio < 0.4:
            complaint = small.render("HURRY UP!", True, RED)
            screen.blit(complaint,
                        (self.x - 40, self.y - 65))


def draw_text(text, x, y, color=WHITE, selected_font=font):
    image = selected_font.render(str(text), True, color)
    screen.blit(image, (x, y))


def draw_bar(x, y, width, height, value, maximum, color):
    pygame.draw.rect(screen, DARK, (x, y, width, height),
                     border_radius=4)

    ratio = max(0, min(1, value / maximum))

    pygame.draw.rect(screen, color,
                     (x, y, width * ratio, height),
                     border_radius=4)


def draw_background():
    screen.fill((205, 215, 195))

    # Back wall and floor.
    pygame.draw.rect(screen, (175, 125, 85), (0, 0, WIDTH, 205))
    pygame.draw.rect(screen, (220, 185, 135), (0, 205, WIDTH, 145))
    pygame.draw.rect(screen, (105, 145, 105), (0, 350, WIDTH, HEIGHT - 350))

    for x in range(0, WIDTH, 80):
        pygame.draw.line(screen, (85, 125, 90), (x, 355), (x, HEIGHT), 1)
    for y in range(370, HEIGHT, 65):
        pygame.draw.line(screen, (85, 125, 90), (0, y), (WIDTH, y), 1)

    pygame.draw.rect(screen, (100, 65, 50), (0, 195, WIDTH, 12))
    pygame.draw.rect(screen, (90, 60, 45), (0, 0, WIDTH, 15))
    draw_text("RECEIPT PANIC CHECKOUT", 20, 25, WHITE, big)

    # Left workstation desk.
    pygame.draw.rect(screen, (105, 65, 45), (35, 205, 490, 145), border_radius=10)
    pygame.draw.rect(screen, (170, 115, 75), (35, 205, 490, 13), border_radius=5)
    draw_text("PRINTING STATION", 55, 215, WHITE, small)

    # Right customer handover counter.
    pygame.draw.rect(screen, (105, 65, 45), (650, 205, 315, 145), border_radius=10)
    pygame.draw.rect(screen, (190, 135, 85), (650, 205, 315, 13), border_radius=5)
    draw_text("RECEIPT HANDOVER", 700, 215, WHITE, small)


def draw_printer(jammed, heat, printing, ready):
    # Small printer on the left side of the desk.
    pygame.draw.rect(screen, (65, 70, 80), (75, 255, 145, 82), border_radius=10)
    pygame.draw.rect(screen, (110, 115, 125), (87, 265, 121, 57), border_radius=7)
    pygame.draw.rect(screen, BLACK, (110, 280, 75, 12), border_radius=3)

    if printing or ready:
        pygame.draw.rect(screen, WHITE, (125, 235, 48, 58))
        draw_text("RECEIPT", 126, 253, BLACK, small)

    pygame.draw.circle(screen, RED if jammed else GREEN, (198, 326), 6)
    draw_text("PRINTER", 112, 339, WHITE, small)
    draw_text("HEAT", 80, 365, WHITE, small)
    draw_bar(130, 367, 90, 10, heat, 100, RED if heat > 70 else GREEN)

    if jammed:
        draw_text("JAMMED! FIX COMPUTER!", 55, 390, RED, small)
    elif ready:
        draw_text("RECEIPT READY! PRESS E", 55, 390, GREEN, small)
    elif printing:
        draw_text("PRINTING...", 105, 390, YELLOW, small)


def draw_computer(computer_jammed):
    # Compact desktop computer beside the printer.
    pygame.draw.rect(screen, (45, 48, 60), (300, 245, 150, 82), border_radius=8)
    pygame.draw.rect(screen, (95, 175, 190), (310, 253, 130, 62), border_radius=4)
    if computer_jammed:
        pygame.draw.rect(screen, (120, 35, 45), (310, 253, 130, 62), border_radius=4)
        draw_text("ERROR!", 345, 270, WHITE)
        draw_text("KEYBOARD JAM", 321, 292, YELLOW, small)
    else:
        draw_text("RECEIPT OS", 335, 263, WHITE, small)
        draw_text("SYSTEM READY", 326, 285, (30, 60, 65), small)
    pygame.draw.rect(screen, (65, 65, 75), (350, 327, 48, 12), border_radius=3)
    pygame.draw.rect(screen, (75, 75, 85), (325, 337, 98, 8), border_radius=3)

    # Keyboard directly below the monitor.
    pygame.draw.rect(screen, (45, 45, 55), (285, 355, 180, 55), border_radius=7)
    for row in range(2):
        for col in range(10):
            pygame.draw.rect(
                screen, (175, 180, 190),
                (295 + col * 16, 363 + row * 19, 12, 13),
                border_radius=2
            )
    pygame.draw.rect(screen, (180, 185, 195), (330, 400, 85, 6), border_radius=3)


def draw_slippery_items(items):
    for item in items:
        x, y = int(item["x"]), int(item["y"])
        pygame.draw.ellipse(screen, (55, 45, 40), (x - 13, y + 8, 28, 8))
        pygame.draw.circle(screen, (235, 220, 185), (x, y), 12)
        pygame.draw.circle(screen, (190, 155, 115), (x - 3, y - 2), 4)
        pygame.draw.circle(screen, (190, 155, 115), (x + 4, y + 3), 3)



def draw_cat(x, y):
    pygame.draw.ellipse(screen, (35, 35, 40),
                        (x - 25, y - 15, 50, 30))

    pygame.draw.circle(screen, (45, 45, 50),
                       (x + 20, y - 8), 17)

    pygame.draw.polygon(screen, (45, 45, 50),
                        [(x + 8, y - 18),
                         (x + 10, y - 37),
                         (x + 24, y - 22)])

    pygame.draw.polygon(screen, (45, 45, 50),
                        [(x + 24, y - 22),
                         (x + 40, y - 35),
                         (x + 39, y - 12)])

    pygame.draw.circle(screen, YELLOW,
                       (x + 15, y - 10), 3)

    pygame.draw.circle(screen, YELLOW,
                       (x + 26, y - 10), 3)


def main():
    global PLAYER_SPEED

    player = Player()

    customers = []
    jobs = []

    money = 0
    score = 0
    missed = 0
    served = 0

    elapsed = 0
    spawn_timer = 0

    print_progress = 0
    print_time = 4
    printer_heat = 0
    printer_jammed = False
    computer_jammed = False
    jam_hits = 0
    slippery_items = []

    receipt_ready = None
    carrying_receipt = None

    printer_level = 1
    player_level = 1

    cat_active = False
    cat_timer = 0
    cat_cooldown = 0
    cat_x = 0
    cat_triggered = False

    running = True
    menu = True
    paused = False
    game_over = False
    won = False

    customer_id = 0
    message = "WELCOME TO YOUR NEW JOB!"
    message_timer = 4

    def new_customer():
        nonlocal customer_id

        customer_id += 1
        customer = Customer(
            customer_id,
            int(elapsed // 60)
        )

        customers.append(customer)
        jobs.append(customer.id)

    def reset_game():
        nonlocal customers, jobs, money, score
        nonlocal missed, served, elapsed, spawn_timer
        nonlocal print_progress, printer_heat, computer_jammed
        nonlocal slippery_items, cat_triggered
        nonlocal printer_jammed, jam_hits
        nonlocal receipt_ready, carrying_receipt
        nonlocal printer_level, player_level
        nonlocal cat_active, cat_timer, cat_cooldown
        nonlocal game_over, won, customer_id
        nonlocal message, message_timer, print_time

        customers = []
        jobs = []

        money = 0
        score = 0
        missed = 0
        served = 0

        elapsed = 0
        spawn_timer = 0

        print_progress = 0
        printer_heat = 0
        printer_jammed = False
        computer_jammed = False
        jam_hits = 0
        slippery_items = []

        receipt_ready = None
        carrying_receipt = None

        printer_level = 1
        player_level = 1
        player.speed = PLAYER_SPEED

        cat_active = False
        cat_timer = 0
        cat_cooldown = 0
        cat_x = 0
        cat_triggered = False

        game_over = False
        won = False

        customer_id = 0
        print_time = 4

        player.x = 520
        player.y = 500
        player.slip_timer = 0

        message = "NEW SHIFT STARTED!"
        message_timer = 3

        new_customer()
        new_customer()

    reset_game()

    while running:
        dt = min(clock.tick(60) / 1000, 0.05)

        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if menu:
                    if event.key == pygame.K_RETURN:
                        menu = False

                elif game_over:
                    if event.key == pygame.K_r:
                        reset_game()

                    if event.key == pygame.K_ESCAPE:
                        menu = True

                elif event.key == pygame.K_ESCAPE:
                    paused = not paused

                elif not paused:

                    if event.key == pygame.K_SPACE:
                        if printer_jammed:
                            if math.hypot(
                                player.x - 150,
                                player.y - 295
                            ) < 125:

                                jam_hits += 1

                                if jam_hits >= 3:
                                    printer_jammed = False
                                    computer_jammed = False
                                    jam_hits = 0
                                    printer_heat = 35
                                    message = "PRINTER FIXED!"
                                    message_timer = 2

                    if event.key == pygame.K_e:

                        if carrying_receipt is not None:

                            target = None

                            for customer in customers:
                                distance = math.hypot(
                                    player.x - customer.x,
                                    player.y - customer.y
                                )

                                if distance < 75:
                                    target = customer
                                    break

                            if target:
                                if target.id == carrying_receipt:
                                    money += 25
                                    score += 100
                                    served += 1

                                    customers.remove(target)
                                    carrying_receipt = None

                                    message = "RECEIPT DELIVERED! +$25"
                                    message_timer = 2

                                else:
                                    message = "WRONG CUSTOMER!"
                                    message_timer = 2

                        elif receipt_ready is not None:

                            if math.hypot(
                                player.x - 150,
                                player.y - 295
                            ) < 125:

                                carrying_receipt = receipt_ready
                                receipt_ready = None

                                message = "RECEIPT COLLECTED!"
                                message_timer = 2

                    if event.key == pygame.K_u:

                        if math.hypot(
                            player.x - 150,
                            player.y - 295
                        ) < 150:

                            if money >= 60:
                                money -= 60
                                printer_level += 1
                                print_time = max(
                                    1.2, print_time - 0.6
                                )

                                message = "PRINTER UPGRADED!"
                                message_timer = 2

                            else:
                                message = "NEED $60 TO UPGRADE!"
                                message_timer = 2

                    if event.key == pygame.K_p:

                        if money >= 50:
                            money -= 50
                            player_level += 1
                            player.speed += 35

                            message = "SPEED UPGRADED!"
                            message_timer = 2

                        else:
                            message = "NEED $50!"
                            message_timer = 2

        if not menu and not paused and not game_over:

            elapsed += dt
            difficulty = int(elapsed // 60)

            spawn_timer += dt

            spawn_interval = max(
                3.0, 9.0 - difficulty * 1.5
            )

            if spawn_timer >= spawn_interval:
                spawn_timer = 0

                if len(customers) < 6:
                    new_customer()

            # Cat events become more frequent over time.

            cat_cooldown -= dt

            cat_chance = min(
                0.08 + elapsed / 700,
                0.45
            )

            if not cat_active and cat_cooldown <= 0:
                if random.random() < cat_chance * dt:
                    cat_active = True
                    cat_timer = random.uniform(5, 9)
                    cat_x = 245
                    cat_triggered = False

                    message = "CAT ON KEYBOARD!"
                    message_timer = 3

            if cat_active:
                cat_timer -= dt
                cat_x += 210 * dt
                if not cat_triggered and 285 <= cat_x <= 465:
                    cat_triggered = True
                    computer_jammed = True
                    printer_jammed = True
                    jam_hits = 0
                    message = "CAT WALKED ON KEYBOARD! PRINTER JAMMED!"
                    message_timer = 3

                if cat_timer <= 0 or cat_x > 520:
                    cat_active = False
                    cat_cooldown = max(
                        8, 24 - elapsed / 15
                    )

            player.update(dt, keys, cat_active)

            # Printer cooling.

            printer_heat = max(
                0, printer_heat - 12 * dt
            )

            # Printer automatically processes jobs.

            if not printer_jammed and not computer_jammed and receipt_ready is None:

                if jobs:
                    print_progress += dt

                    printer_heat += 9 * dt

                    if printer_heat >= 100:
                        printer_jammed = True
                        print_progress = 0
                        message = "PRINTER OVERHEATED!"
                        message_timer = 3

                    elif print_progress >= print_time:

                        next_id = jobs.pop(0)

                        if any(c.id == next_id for c in customers):
                            receipt_ready = next_id

                        print_progress = 0

                        if receipt_ready is not None:
                            printer_heat = min(
                                100, printer_heat + 12
                            )

            # Random paper jams.

            if not printer_jammed and not computer_jammed and receipt_ready is None:
                jam_chance = min(
                    0.025 + difficulty * 0.025,
                    0.15
                )

                if jobs and random.random() < jam_chance * dt:
                    printer_jammed = True
                    print_progress = 0
                    message = "PAPER JAM!"
                    message_timer = 3

            # Angry customers throw slippery paper balls onto the floor.
            for customer in customers:
                if customer.patience < customer.max_patience * 0.35:
                    customer.complaint_timer += dt
                    if customer.complaint_timer >= 3.5:
                        customer.complaint_timer = 0
                        target_x = random.randint(120, 590)
                        target_y = random.randint(405, 555)
                        slippery_items.append({
                            "x": float(customer.x),
                            "y": float(customer.y + 35),
                            "tx": target_x,
                            "ty": target_y,
                            "life": 18
                        })
                        message = "ANGRY CUSTOMER THREW TRASH!"
                        message_timer = 2

            for item in slippery_items[:]:
                item["x"] += (item["tx"] - item["x"]) * min(1, 3 * dt)
                item["y"] += (item["ty"] - item["y"]) * min(1, 3 * dt)
                item["life"] -= dt
                if item["life"] <= 0:
                    slippery_items.remove(item)
                elif math.hypot(player.x - item["x"], player.y - item["y"]) < 25:
                    player.slip_timer = 1.6
                    slippery_items.remove(item)
                    message = "WHOOPS! YOU SLIPPED!"
                    message_timer = 2

            # Customer patience.
            for customer in customers[:]:
                customer.update(dt)

                if customer.patience <= 0:
                    customers.remove(customer)

                    jobs = [
                        job for job in jobs
                        if job != customer.id
                    ]

                    if receipt_ready == customer.id:
                        receipt_ready = None

                    if carrying_receipt == customer.id:
                        carrying_receipt = None

                    missed += 1

                    message = "CUSTOMER LEFT ANGRY!"
                    message_timer = 3

            if missed >= 5:
                game_over = True

            if elapsed >= SHIFT_LENGTH:
                game_over = True
                won = True

            if message_timer > 0:
                message_timer -= dt

        # DRAWING

        draw_background()

        draw_text("CUSTOMER QUEUE", 700, 80, WHITE)

        for customer in customers:
            customer.draw()

        # Printer.

        draw_printer(
            printer_jammed,
            printer_heat,
            bool(jobs) and not printer_jammed and not computer_jammed,
            receipt_ready is not None
        )
        draw_computer(computer_jammed)
        draw_slippery_items(slippery_items)

        if cat_active:
            draw_cat(int(cat_x), 375)

        # Player.

        player.draw()

        # Carrying receipt.

        if carrying_receipt is not None:
            pygame.draw.rect(
                screen, WHITE,
                (player.x + 15, player.y - 35, 28, 38)
            )

            draw_text("RECEIPT",
                      player.x + 17, player.y - 28,
                      BLACK, small)

        # Top information panel.

        pygame.draw.rect(screen, DARK,
                         (0, 0, WIDTH, 65))

        draw_text("RECEIPT PANIC!", 15, 12, YELLOW)

        draw_text(
            f"SHIFT: {int(elapsed)} / {SHIFT_LENGTH}s",
            270, 17
        )

        draw_text(f"MONEY: ${money}", 510, 17, GREEN)

        draw_text(f"SERVED: {served}", 690, 17)

        draw_text(f"MISSED: {missed}/5", 830, 17, RED)

        # Bottom instructions.

        pygame.draw.rect(screen, DARK,
                         (0, 590, WIDTH, 60))

        draw_text(
            "WASD: MOVE    E: INTERACT    SPACE: FIX COMPUTER / PRINTER",
            20, 600, WHITE, small
        )

        draw_text(
            "U: PRINTER UPGRADE ($60)    P: SPEED UPGRADE ($50)    AVOID PAPER!",
            450, 600, WHITE, small
        )

        # Current job information.

        if jobs:
            draw_text(
                f"Orders waiting: {len(jobs)}",
                20, 380, YELLOW
            )
        else:
            draw_text("NO ORDERS", 20, 380, GREEN)

        if carrying_receipt is not None:
            draw_text(
                "TAKE THE RECEIPT TO THE CUSTOMER COUNTER!",
                300, 565, YELLOW
            )

        elif receipt_ready is not None:
            draw_text(
                "COLLECT YOUR PRINTED RECEIPT!",
                350, 565, GREEN
            )

        # Message display.

        if message_timer > 0 and not game_over:
            pygame.draw.rect(
                screen, DARK,
                (320, 65, 360, 35),
                border_radius=6
            )

            label = small.render(
                message, True, YELLOW
            )

            screen.blit(
                label,
                label.get_rect(center=(500, 82))
            )

        # Pause screen.

        if paused and not menu:
            overlay = pygame.Surface(
                (WIDTH, HEIGHT), pygame.SRCALPHA
            )

            overlay.fill((0, 0, 0, 175))
            screen.blit(overlay, (0, 0))

            draw_text(
                "GAME PAUSED", 340, 230,
                YELLOW, big
            )

            draw_text(
                "Press ESC to resume",
                375, 320
            )

        # Main menu.

        if menu:
            screen.fill((45, 50, 65))

            draw_text(
                "RECEIPT PANIC!",
                245, 130, YELLOW, big
            )

            draw_text(
                "THE WORST CASHIER JOB EVER",
                320, 205, WHITE
            )

            draw_text(
                "Print receipts. Fix jams. Serve customers.",
                275, 280
            )

            draw_text(
                "Cats jam the computer. Angry customers throw slippery trash!",
                315, 320, PINK
            )

            pygame.draw.rect(
                screen, GREEN,
                (360, 390, 280, 65),
                border_radius=12
            )

            draw_text(
                "PRESS ENTER TO START",
                390, 410, WHITE
            )

            draw_text(
                "WASD to move | E to interact | SPACE to fix",
                270, 500, WHITE, small
            )

        # Game over.

        if game_over:
            overlay = pygame.Surface(
                (WIDTH, HEIGHT), pygame.SRCALPHA
            )

            overlay.fill((0, 0, 0, 190))
            screen.blit(overlay, (0, 0))

            if won:
                draw_text(
                    "SHIFT COMPLETE!",
                    260, 180, GREEN, big
                )
            else:
                draw_text(
                    "YOU GOT FIRED!",
                    275, 180, RED, big
                )

            draw_text(
                f"Customers served: {served}",
                390, 280
            )

            draw_text(
                f"Money earned: ${money}",
                390, 320
            )

            draw_text(
                f"Final score: {score}",
                390, 360
            )

            draw_text(
                "Press R to play again",
                385, 430, YELLOW
            )

            draw_text(
                "Press ESC for main menu",
                370, 470, WHITE
            )

        pygame.display.flip()

    pygame.quit()


main()
