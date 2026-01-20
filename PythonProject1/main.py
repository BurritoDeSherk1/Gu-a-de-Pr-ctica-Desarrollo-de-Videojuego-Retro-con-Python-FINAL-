import pygame
import sys
import math
import random

pygame.init()

# ================= VENTANA =================
ANCHO, ALTO = 800, 500
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Contra - Stage 1")

reloj = pygame.time.Clock()
FPS = 60

# ================= MENU =================
estado_juego = "menu"   # menu | jugando | gameover

fuente_menu = pygame.font.SysFont("Arial", 36, bold=True)
fuente_titulo = pygame.font.SysFont("Arial", 64, bold=True)

opciones_menu = ["START", "EXIT"]
opcion_actual = 0

# ================= CÁMARA =================
camera_x = 0

# ================= STAGE =================
plataformas = [
    pygame.Rect(0, 380, 5000, 40),
    pygame.Rect(700, 320, 200, 20),
    pygame.Rect(1400, 300, 250, 20),
    pygame.Rect(2200, 340, 200, 20),
]

# ================= CARGA =================
def cargar_sprite(path, escala):
    img = pygame.image.load(path).convert_alpha()
    w, h = img.get_size()
    return pygame.transform.scale(img, (w // escala, h // escala))

ESCALA = 4

# ================= PLAYER SPRITES =================
idle_d = cargar_sprite("imagenes/protagonista/BillRizer.png", ESCALA)
idle_i = idle_d

run_d = [
    cargar_sprite("imagenes/protagonista/correr1.png", ESCALA),
    cargar_sprite("imagenes/protagonista/correr2.png", ESCALA),
    cargar_sprite("imagenes/protagonista/correr3.png", ESCALA),
    cargar_sprite("imagenes/protagonista/correr2.png", ESCALA),
]
run_i = [
    cargar_sprite("imagenes/protagonista/correr1iz.png", ESCALA),
    cargar_sprite("imagenes/protagonista/correr2iz.png", ESCALA),
    cargar_sprite("imagenes/protagonista/correr3iz.png", ESCALA),
    cargar_sprite("imagenes/protagonista/correr2iz.png", ESCALA),
]

salto_d = cargar_sprite("imagenes/protagonista/saltar.png", ESCALA)
salto_i = cargar_sprite("imagenes/protagonista/saltariz.png", ESCALA)

agachado_d = [
    cargar_sprite("imagenes/protagonista/agachado.png", ESCALA),
    cargar_sprite("imagenes/protagonista/agachado2.png", ESCALA),
    cargar_sprite("imagenes/protagonista/agachado3.png", ESCALA),
]
agachado_i = [
    cargar_sprite("imagenes/protagonista/agachadoiz.png", ESCALA),
    cargar_sprite("imagenes/protagonista/agachado2iz.png", ESCALA),
    cargar_sprite("imagenes/protagonista/agachado3iz.png", ESCALA),
]

acostado_d = cargar_sprite("imagenes/protagonista/acostado.png", ESCALA)
acostado_i = cargar_sprite("imagenes/protagonista/acostadoiz.png", ESCALA)

arriba_d = [
    cargar_sprite("imagenes/protagonista/arribadiagodere.png", ESCALA),
    cargar_sprite("imagenes/protagonista/arribadiagodere2.png", ESCALA),
    cargar_sprite("imagenes/protagonista/arribadiagodere3.png", ESCALA),
]
arriba_i = [
    cargar_sprite("imagenes/protagonista/arribadiagoiz.png", ESCALA),
    cargar_sprite("imagenes/protagonista/arribadiagoiz2.png", ESCALA),
    cargar_sprite("imagenes/protagonista/arribadiagoiz3.png", ESCALA),
]

abajo_d = [
    cargar_sprite("imagenes/protagonista/abajodiagodere.png", ESCALA),
    cargar_sprite("imagenes/protagonista/abajodiagodere2.png", ESCALA),
    cargar_sprite("imagenes/protagonista/abajodiagodere3.png", ESCALA),
]
abajo_i = [
    cargar_sprite("imagenes/protagonista/abajodiagoiz.png", ESCALA),
    cargar_sprite("imagenes/protagonista/abajodiagoiz2.png", ESCALA),
    cargar_sprite("imagenes/protagonista/abajodiagoiz3.png", ESCALA),
]

# ================= MUERTE PLAYER =================
muerte_frames = [
    cargar_sprite("imagenes/protagonista/muerte.png", ESCALA),
    cargar_sprite("imagenes/protagonista/muerte2.png", ESCALA),
    cargar_sprite("imagenes/protagonista/muerte3.png", ESCALA),
]

# ================= PLAYER =================
x, y = 100, 200
vel_x, vel_y = 5, 0
GRAVEDAD = 1
FUERZA_SALTO = -18
en_suelo = False

mirando = "derecha"
direccion = "derecha"
contador = 0

vida_jugador = 3
invencible = 0

estado_jugador = "vivo"   # vivo | muriendo
contador_muerte = 0
frame_muerte = 0
retroceso_muerte = 0

# ================= OFFSET DISPARO =================
OFFSET_X = 28            # adelante del arma
OFFSET_Y_NORMAL = 22     # parado
OFFSET_Y_AGACHADO = 34   # agachado
OFFSET_Y_ACOSTADO = 42   # acostado
OFFSET_Y_ARRIBA = 10     # apuntando arriba
OFFSET_Y_ABAJO = 38      # apuntando abajo

# ================= DISPARO =================
balas = []
VEL_BALA = 10

cooldown_disparo = 0


# ================= ENEMIGOS =================
enemigos = []
balas_enemigas = []

# ================= POWER UPS =================
powerups = []   # ← AQUÍ MISMO
arma_actual = "NORMAL"

enemigo_base = cargar_sprite("imagenes/enemigos/enemigo1.png", ESCALA)
enemigo_salto = cargar_sprite("imagenes/enemigos/enemigo1salto.png", ESCALA)
enemigo_var2 = cargar_sprite("imagenes/enemigos/enemigo1variant2.png", ESCALA)
enemigo_var3 = cargar_sprite("imagenes/enemigos/enemigo1variant3.png", ESCALA)

enemigo_frames = [
    enemigo_base,
    enemigo_var2,
    enemigo_var3,
    enemigo_var2
]

spawn_enemigos = [600, 1000, 1400, 1800]
VEL_BALA_ENEMIGA = 6

# ================= MÁQUINAS =================
maquina_img = cargar_sprite("imagenes/enemigos/maquina.png", ESCALA)
explosion_img = cargar_sprite("imagenes/enemigos/explosion.png", ESCALA)
explosion_persona_img = cargar_sprite(
    "imagenes/enemigos/explosionpersona.png",
    ESCALA
)
explosiones_persona = []
maquinas = []
spawn_maquinas = [1200, 2200]

# ================= POWER UPS (IMÁGENES) =================
powerup_imgs = {
    "F": cargar_sprite("imagenes/enemigos/F.png", ESCALA),
    "S": cargar_sprite("imagenes/enemigos/S.png", ESCALA),
    "R": cargar_sprite("imagenes/enemigos/R.png", ESCALA),
    "L": cargar_sprite("imagenes/enemigos/L.png", ESCALA),
    "M": cargar_sprite("imagenes/enemigos/M.png", ESCALA),
}

# ================= BALAS (SPRITES) =================
bala_img = pygame.image.load("imagenes/protagonista/bala.png").convert_alpha()
bala_img = pygame.transform.scale(bala_img, (50, 70))  # tamaño tipo Contra

vida_img = pygame.image.load("imagenes/protagonista/vida.png").convert_alpha()
vida_img = pygame.transform.scale(
    vida_img,
    (vida_img.get_width() // ESCALA, vida_img.get_height() // ESCALA)
)


bala_enemiga_img = pygame.image.load("imagenes/enemigos/balaenemigos.png").convert_alpha()
bala_enemiga_img = pygame.transform.scale(bala_enemiga_img, (40, 50))

# ================= VOLADORES =================
volador_img = cargar_sprite("imagenes/enemigos/volador.png", ESCALA)

# ================= POWER UPS =================
power_imgs = {
    "F": cargar_sprite("imagenes/enemigos/F.png", ESCALA),
    "S": cargar_sprite("imagenes/enemigos/S.png", ESCALA),
    "R": cargar_sprite("imagenes/enemigos/R.png", ESCALA),
    "L": cargar_sprite("imagenes/enemigos/L.png", ESCALA),
    "M": cargar_sprite("imagenes/enemigos/M.png", ESCALA),
}

voladores = []


spawn_voladores = [800, 1300, 1700, 2100]



def disparar():
    global cooldown_disparo

    dx, dy = 0, 0
    if direccion == "derecha":
        dx = 1
    elif direccion == "izquierda":
        dx = -1
    elif direccion == "arriba_d":
        dx, dy = 1, -1
    elif direccion == "arriba_i":
        dx, dy = -1, -1
    elif direccion == "abajo_d":
        dx, dy = 1, 1
    elif direccion == "abajo_i":
        dx, dy = -1, 1

    mag = math.hypot(dx, dy)
    if mag != 0:
        dx /= mag
        dy /= mag

    bx = x + OFFSET_X if mirando == "derecha" else x
    by = y + OFFSET_Y_NORMAL

    if estado_agachado:
        by = y + OFFSET_Y_AGACHADO
    elif estado_acostado:
        by = y + OFFSET_Y_ACOSTADO
    elif direccion.startswith("arriba"):
        by = y + OFFSET_Y_ARRIBA
    elif direccion.startswith("abajo"):
        by = y + OFFSET_Y_ABAJO

    # ================= ARMAS =================
    if arma_actual == "NORMAL":
        cooldown_disparo = 15
        balas.append({
            "x": bx,
            "y": by,
            "dx": dx * VEL_BALA,
            "dy": dy * VEL_BALA
        })

    elif arma_actual == "F":
        cooldown_disparo = 20
        for angulo in [-0.3, 0, 0.3]:
            ndx = dx * math.cos(angulo) - dy * math.sin(angulo)
            ndy = dx * math.sin(angulo) + dy * math.cos(angulo)
            balas.append({
                "x": bx,
                "y": by,
                "dx": ndx * VEL_BALA,
                "dy": ndy * VEL_BALA
            })

    elif arma_actual == "S":
        cooldown_disparo = 22
        for angulo in [-0.6, -0.3, 0, 0.3, 0.6]:
            ndx = dx * math.cos(angulo) - dy * math.sin(angulo)
            ndy = dx * math.sin(angulo) + dy * math.cos(angulo)
            balas.append({
                "x": bx,
                "y": by,
                "dx": ndx * VEL_BALA,
                "dy": ndy * VEL_BALA
            })

    elif arma_actual == "L":
        cooldown_disparo = 10
        balas.append({
            "x": bx,
            "y": by,
            "dx": dx * (VEL_BALA * 2),
            "dy": dy * (VEL_BALA * 2),
            "pierce": True
        })

    elif arma_actual == "R":
        cooldown_disparo = 5
        balas.append({
            "x": bx,
            "y": by,
            "dx": dx * VEL_BALA,
            "dy": dy * VEL_BALA
        })

    elif arma_actual == "M":
        cooldown_disparo = 10
        balas.append({
            "x": bx,
            "y": by - 6,
            "dx": dx * VEL_BALA,
            "dy": dy * VEL_BALA
        })
        balas.append({
            "x": bx,
            "y": by + 6,
            "dx": dx * VEL_BALA,
            "dy": dy * VEL_BALA
        })


# ================= LOOP =================
while True:
    reloj.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # ----- MENU -----
        if estado_juego == "menu":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    opcion_actual = (opcion_actual - 1) % len(opciones_menu)

                elif event.key == pygame.K_s:
                    opcion_actual = (opcion_actual + 1) % len(opciones_menu)

                elif event.key == pygame.K_RETURN:
                    if opciones_menu[opcion_actual] == "START":
                        estado_juego = "jugando"

                    elif opciones_menu[opcion_actual] == "EXIT":
                        pygame.quit()
                        sys.exit()

        # ----- JUGANDO -----
        elif estado_juego == "jugando":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e and cooldown_disparo == 0:
                    disparar()

    # ================= MENU =================
    if estado_juego == "menu":
        pantalla.fill((0, 0, 0))

        titulo = fuente_titulo.render("CONTRA", True, (255, 0, 0))
        pantalla.blit(
            titulo,
            (ANCHO // 2 - titulo.get_width() // 2, 100)
        )

        for i, texto in enumerate(opciones_menu):
            color = (255, 255, 0) if i == opcion_actual else (255, 255, 255)
            opcion = fuente_menu.render(texto, True, color)
            pantalla.blit(
                opcion,
                (ANCHO // 2 - opcion.get_width() // 2, 230 + i * 50)
            )

        pygame.display.update()
        continue

    # ---------- COOLDOWN DISPARO ----------
    if cooldown_disparo > 0:
        cooldown_disparo -= 1




    # ---------- INPUT ----------
    teclas = pygame.key.get_pressed()
    moviendo = False

    estado_agachado = teclas[pygame.K_LCTRL] and en_suelo
    estado_acostado = teclas[pygame.K_c] and en_suelo

    if estado_jugador == "vivo":
        if teclas[pygame.K_d]:
            x += vel_x
            moviendo = True
            mirando = "derecha"
        if teclas[pygame.K_a]:
            x -= vel_x
            moviendo = True
            mirando = "izquierda"

    if teclas[pygame.K_SPACE] and en_suelo:
        vel_y = FUERZA_SALTO
        en_suelo = False

    # ---------- FÍSICAS ----------
    if estado_jugador == "vivo":
        vel_y += GRAVEDAD
        y += vel_y

    jugador_rect = pygame.Rect(x, y, idle_d.get_width(), idle_d.get_height())
    en_suelo = False
    for p in plataformas:
        if jugador_rect.colliderect(p) and vel_y >= 0:
            y = p.y - idle_d.get_height()
            vel_y = 0
            en_suelo = True

    # ---------- CÁMARA ----------
    if x - camera_x > 400:
        camera_x = x - 400

    # ---------- DIRECCIÓN ----------
    if teclas[pygame.K_w]:
        direccion = "arriba_d" if mirando == "derecha" else "arriba_i"
    elif teclas[pygame.K_s]:
        direccion = "abajo_d" if mirando == "derecha" else "abajo_i"
    else:
        direccion = mirando

    # ---------- DIRECCIÓN ----------
    if teclas[pygame.K_w]:
        direccion = "arriba_d" if mirando == "derecha" else "arriba_i"
    elif teclas[pygame.K_s]:
        direccion = "abajo_d" if mirando == "derecha" else "abajo_i"
    else:
        direccion = mirando

    # ---------- MUERTE DEL JUGADOR ----------
    if estado_jugador == "muriendo":
        contador_muerte += 1

        if contador_muerte % 8 == 0:
            frame_muerte += 1
            frame_muerte = min(frame_muerte, len(muerte_frames) - 1)

        x += retroceso_muerte
        vel_y = 0

        if frame_muerte == len(muerte_frames) - 1 and contador_muerte > 40:
            estado_jugador = "vivo"
            invencible = 120
            frame_muerte = 0
            contador_muerte = 0

    # ---------- ANIMACIÓN PLAYER ----------
    if estado_jugador == "muriendo":
        sprite = muerte_frames[frame_muerte]

    elif not en_suelo:
        sprite = salto_d if mirando == "derecha" else salto_i

    elif estado_acostado:
        sprite = acostado_d if mirando == "derecha" else acostado_i

    elif estado_agachado:
        contador = (contador + 1) % (len(agachado_d) * 10)
        sprite = agachado_d[contador // 10] if mirando == "derecha" else agachado_i[contador // 10]

    elif direccion.startswith("arriba"):
        contador = (contador + 1) % (len(arriba_d) * 10)
        sprite = arriba_d[contador // 10] if mirando == "derecha" else arriba_i[contador // 10]

    elif direccion.startswith("abajo"):
        contador = (contador + 1) % (len(abajo_d) * 10)
        sprite = abajo_d[contador // 10] if mirando == "derecha" else abajo_i[contador // 10]

    elif moviendo:
        contador = (contador + 1) % (len(run_d) * 8)
        sprite = run_d[contador // 8] if mirando == "derecha" else run_i[contador // 8]

    else:
        sprite = idle_d if mirando == "derecha" else idle_i
        contador = 0

    # ---------- SPAWN ENEMIGOS ----------
    for pos in spawn_enemigos[:]:
        if camera_x > pos:
            enemigos.append({
                "x": pos + 400,
                "y": 300,
                "vy": 0,
                "estado": "suelo",
                "frames": enemigo_frames,
                "frame": 0,
                "contador": 0,
                "cooldown": random.randint(60, 120),
                "vida": 1
            })
            spawn_enemigos.remove(pos)

    # ---------- UPDATE ENEMIGOS ----------
    for e in enemigos[:]:
        e["x"] -= 2

        if random.randint(0, 120) == 0 and e["estado"] == "suelo":
            e["estado"] = "salto"
            e["vy"] = -15

        if e["estado"] == "salto":
            e["vy"] += GRAVEDAD
            e["y"] += e["vy"]
            if e["y"] >= 300:
                e["y"] = 300
                e["estado"] = "suelo"

        if e["estado"] == "suelo":
            e["contador"] += 1
            if e["contador"] >= 10:
                e["frame"] = (e["frame"] + 1) % len(e["frames"])
                e["contador"] = 0

        e["cooldown"] -= 1
        if e["cooldown"] <= 0:
            balas_enemigas.append({
                "x": e["x"],
                "y": e["y"] + 20,
                "dx": -VEL_BALA_ENEMIGA
            })
            e["cooldown"] = random.randint(90, 150)

    # ---------- SPAWN MÁQUINAS ----------
    for pos in spawn_maquinas[:]:
        if camera_x > pos:
            maquinas.append({
                "x": pos + 400,
                "y": 350,
                "vida": 5,
                "cooldown": 60
            })
            spawn_maquinas.remove(pos)

            # ---------- SPAWN VOLADORES ----------
            for pos_v in spawn_voladores[:]:
                if camera_x > pos_v:
                    voladores.append({
                        "x": pos_v + 400,
                        "y": 120,
                        "base_y": 120,
                        "fase": 0,
                        "vida": 1,
                        "cooldown": random.randint(60, 120)
                    })
                    spawn_voladores.remove(pos_v)



    # ---------- UPDATE MÁQUINAS ----------
    for m in maquinas[:]:
        m["cooldown"] -= 1
        if m["cooldown"] <= 0:
            balas_enemigas.append({
                "x": m["x"],
                "y": m["y"] + 15,
                "dx": -VEL_BALA_ENEMIGA
            })
            m["cooldown"] = 60

    # ---------- UPDATE BALAS ----------
    for b in balas[:]:
        b["x"] += b["dx"]
        b["y"] += b["dy"]

        bala_rect = pygame.Rect(
            b["x"],
            b["y"],
            bala_img.get_width(),
            bala_img.get_height()
        )


        # ----- ENEMIGOS TERRESTRES -----
        for e in enemigos[:]:
            if bala_rect.colliderect(
                    pygame.Rect(
                        e["x"], e["y"],
                        enemigo_base.get_width(),
                        enemigo_base.get_height()
                    )
            ):
                e["vida"] -= 1
                if not b.get("pierce", False):
                    balas.remove(b)

                if e["vida"] <= 0:
                    explosiones_persona.append({
                        "x": e["x"],
                        "y": e["y"],
                        "tiempo": 15
                    })
                    enemigos.remove(e)
                break

        else:  # solo entra si NO chocó con enemigos
            # ----- MÁQUINAS -----
            for m in maquinas[:]:
                if bala_rect.colliderect(
                        pygame.Rect(
                            m["x"], m["y"],
                            maquina_img.get_width(),
                            maquina_img.get_height()
                        )
                ):
                    m["vida"] -= 1
                    balas.remove(b)

                    if m["vida"] <= 0:
                        m["explosion"] = 20
                    break

            else:
                # ----- VOLADORES -----
                for v in voladores[:]:
                    if bala_rect.colliderect(
                            pygame.Rect(
                                v["x"], v["y"],
                                volador_img.get_width(),
                                volador_img.get_height()
                            )
                    ):
                        balas.remove(b)

                        # explosión tipo persona
                        explosiones_persona.append({
                            "x": v["x"],
                            "y": v["y"],
                            "tiempo": 15
                        })

                        # soltar power-up
                        letra = random.choice(["F", "S", "R", "L", "M"])
                        powerups.append({
                            "x": v["x"],
                            "y": v["y"],
                            "tipo": letra
                        })

                        voladores.remove(v)
                        break

    # ---------- EXPLOSIONES ----------
    for m in maquinas[:]:
        if "explosion" in m:
            m["explosion"] -= 1
            if m["explosion"] <= 0:
                maquinas.remove(m)

    # ---------- DAÑO AL JUGADOR ----------
    if invencible > 0:
        invencible -= 1

    for b in balas_enemigas[:]:
        b["x"] += b["dx"]

        if pygame.Rect(
                b["x"],
                b["y"],
                bala_enemiga_img.get_width(),
                bala_enemiga_img.get_height()
        ).colliderect(jugador_rect):

            if invencible == 0 and estado_jugador == "vivo":
                vida_jugador -= 1
                invencible = 60

                estado_jugador = "muriendo"
                contador_muerte = 0
                frame_muerte = 0
                retroceso_muerte = 20

                print("VIDA:", vida_jugador)

            balas_enemigas.remove(b)

    if vida_jugador <= 0:
        print("GAME OVER")
        pygame.quit()
        sys.exit()

    for ex in explosiones_persona[:]:
        ex["tiempo"] -= 1
        if ex["tiempo"] <= 0:
            explosiones_persona.remove(ex)

            # ---------- UPDATE POWER UPS ----------
    for p in powerups[:]:

                # caída
                p["y"] += 2

                power_rect = pygame.Rect(
                    p["x"],
                    p["y"],
                    powerup_imgs[p["tipo"]].get_width(),
                    powerup_imgs[p["tipo"]].get_height()
                )

                # colisión con plataformas
                for plat in plataformas:
                    if power_rect.colliderect(plat):
                        p["y"] = plat.y - powerup_imgs[p["tipo"]].get_height()
                        break

                # recoger power-up
                if power_rect.colliderect(jugador_rect) and estado_jugador == "vivo":
                    arma_actual = p["tipo"]
                    cooldown_disparo = 0
                    print("ARMA CAMBIADA A:", arma_actual)
                    powerups.remove(p)
                    continue

                # si cae fuera de pantalla
                if p["y"] > ALTO:
                    powerups.remove(p)


    pantalla.fill((20, 20, 20))

    # ---------- DIBUJO VIDAS ----------
    for i in range(vida_jugador):
        pantalla.blit(
            vida_img,
            (10 + i * (vida_img.get_width() + 5), 10)
        )

    # ---------- DIBUJO ----------



    for p in plataformas:
        pygame.draw.rect(
            pantalla, (60,120,60),
            pygame.Rect(p.x - camera_x, p.y, p.width, p.height)
        )

    pantalla.blit(sprite, (x - camera_x, y))

    for e in enemigos:
        sprite_e = enemigo_salto if e["estado"] == "salto" else e["frames"][e["frame"]]
        pantalla.blit(sprite_e, (e["x"] - camera_x, e["y"]))

    for m in maquinas:
        if "explosion" in m:
            pantalla.blit(explosion_img, (m["x"] - camera_x, m["y"]))
        else:
            pantalla.blit(maquina_img, (m["x"] - camera_x, m["y"]))

    for b in balas:
        pantalla.blit(bala_img, (b["x"] - camera_x, b["y"]))

    for b in balas_enemigas:
        pantalla.blit(bala_enemiga_img, (b["x"] - camera_x, b["y"]))

        for ex in explosiones_persona:
            pantalla.blit(
                explosion_persona_img,
                (ex["x"] - camera_x, ex["y"])
            )

    # ---------- DIBUJO VOLADORES ----------
    for v in voladores:
        pantalla.blit(volador_img, (v["x"] - camera_x, v["y"]))



    # ---------- DIBUJO POWER UPS ----------
    for p in powerups:
        pantalla.blit(
            powerup_imgs[p["tipo"]],
            (p["x"] - camera_x, p["y"])
        )

    pygame.display.update()
