-- Borramos las tablas si ya existían para empezar de cero
DROP TABLE IF EXISTS juegos;
DROP TABLE IF EXISTS usuarios;

-- Tabla de juegos con los mismos campos que games.js de la P1B.
-- SERIAL hace que PostgreSQL ponga el id solo (1, 2, 3...).
-- TEXT[] es una lista de textos
CREATE TABLE juegos (
  id SERIAL PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  imagen VARCHAR(200),
  url VARCHAR(200),
  valoracion INTEGER,
  etiquetas TEXT[],
  plataformas TEXT[],
  fecha DATE,
  creador VARCHAR(100),
  descripcion TEXT,
  modos TEXT[],
  ventas INTEGER,
  pegi INTEGER
);

-- Tabla de usuarios que pueden añadir, editar y borrar juegos.
CREATE TABLE usuarios (
  id SERIAL PRIMARY KEY,
  usuario VARCHAR(50) UNIQUE NOT NULL,
  password VARCHAR(200) NOT NULL,
  token VARCHAR(64)
);

-- Usuario admin con contraseña admin. No se guarda la contraseña, se guarda su hash.
-- El hash lo sacamos con un comando de Python.
INSERT INTO usuarios (usuario, password) VALUES
  ('admin', 'scrypt:32768:8:1$VqsLwsMrja5ml671$4bdce49778283f6d86d8deb39f71b97afc57d1419bf6b27b3d004793ae10bedb4c40380b67a121f955072f53457b7d1efbdc18047f1437ddab0022c4be3e2933');

-- Los 10 juegos de la P1B
INSERT INTO juegos (nombre, imagen, url, valoracion, etiquetas, plataformas, fecha, creador, descripcion, modos, ventas, pegi) VALUES
  ('Minecraft', '/img/minecraft.png', 'https://en.wikipedia.org/wiki/Minecraft', 93,
   ARRAY['Sandbox', 'Supervivencia'],
   ARRAY['PC', 'PlayStation', 'Xbox', 'Switch', 'Móvil'],
   '2011-11-18', 'Mojang Studios',
   'Mundo abierto formado por bloques donde el jugador explora, recoge recursos y construye libremente. Combina creatividad y supervivencia frente a criaturas nocturnas.',
   ARRAY['Un jugador', 'Multijugador'], 400000000, 7),
  ('Grand Theft Auto V', '/img/gta-v.png', 'https://en.wikipedia.org/wiki/Grand_Theft_Auto_V', 97,
   ARRAY['Acción', 'Aventura', 'Mundo abierto'],
   ARRAY['PC', 'PlayStation', 'Xbox'],
   '2013-09-17', 'Rockstar North',
   'Aventura de acción en mundo abierto ambientada en la ciudad ficticia de Los Santos. Tres criminales protagonistas planean atracos mientras el jugador conduce, dispara y explora libremente.',
   ARRAY['Un jugador', 'Multijugador'], 230000000, 18),
  ('Red Dead Redemption 2', '/img/rdr2.jpg', 'https://en.wikipedia.org/wiki/Red_Dead_Redemption_2', 97,
   ARRAY['Acción', 'Aventura', 'Western'],
   ARRAY['PC', 'PlayStation', 'Xbox'],
   '2018-10-26', 'Rockstar Games',
   'Aventura de acción en mundo abierto ambientada en el salvaje oeste americano de 1899. El forajido Arthur Morgan cabalga, caza y sobrevive junto a su banda perseguida por la ley.',
   ARRAY['Un jugador', 'Multijugador'], 87000000, 18),
  ('Wii Sports', '/img/wii-sports.jpg', 'https://en.wikipedia.org/wiki/Wii_Sports', 76,
   ARRAY['Deportes', 'Familiar'],
   ARRAY['Wii'],
   '2006-11-19', 'Nintendo EAD',
   'Colección de deportes como tenis, bolos, golf, béisbol y boxeo que se juegan moviendo el mando de Wii. Pensado para jugar en familia y con amigos.',
   ARRAY['Un jugador', 'Multijugador'], 82900000, 7),
  ('Mario Kart 8 / Deluxe', '/img/mario-kart-8.jpg', 'https://en.wikipedia.org/wiki/Mario_Kart_8', 88,
   ARRAY['Carreras', 'Karts'],
   ARRAY['Wii U', 'Switch'],
   '2014-05-29', 'Nintendo EAD',
   'Juego de carreras de karts con los personajes de Mario. Los circuitos antigravedad y los objetos sorpresa hacen cada carrera caótica y divertida con amigos.',
   ARRAY['Un jugador', 'Multijugador local', 'Multijugador online'], 79540000, 3),
  ('PUBG: Battlegrounds', '/img/pubg.png', 'https://en.wikipedia.org/wiki/PUBG:_Battlegrounds', 86,
   ARRAY['Battle royale', 'Disparos'],
   ARRAY['PC', 'PlayStation', 'Xbox'],
   '2017-12-20', 'PUBG Studios',
   'Battle royale donde cien jugadores saltan en paracaídas sobre una isla, buscan armas y luchan por sobrevivir. La zona segura se reduce hasta que solo queda un ganador.',
   ARRAY['Multijugador'], 75000000, 16),
  ('Terraria', '/img/terraria.jpg', 'https://en.wikipedia.org/wiki/Terraria', 83,
   ARRAY['Sandbox', 'Aventura', '2D'],
   ARRAY['PC', 'PlayStation', 'Xbox', 'Switch', 'Móvil'],
   '2011-05-16', 'Re-Logic',
   'Aventura sandbox en 2D donde el jugador excava, construye y explora un mundo lleno de cuevas. Combina recursos, fabricación de objetos y combates contra jefes.',
   ARRAY['Un jugador', 'Multijugador'], 70000000, 12),
  ('The Elder Scrolls V: Skyrim', '/img/skyrim.png', 'https://en.wikipedia.org/wiki/The_Elder_Scrolls_V:_Skyrim', 94,
   ARRAY['Rol', 'Fantasía', 'Mundo abierto'],
   ARRAY['PC', 'PlayStation', 'Xbox', 'Switch'],
   '2011-11-11', 'Bethesda Game Studios',
   'Juego de rol de fantasía en mundo abierto en la región nórdica de Skyrim. El jugador explora montañas y mazmorras, aprende magia y se enfrenta al regreso de los dragones.',
   ARRAY['Un jugador'], 65000000, 18),
  ('The Witcher 3: Wild Hunt', '/img/witcher-3.jpg', 'https://en.wikipedia.org/wiki/The_Witcher_3:_Wild_Hunt', 93,
   ARRAY['Rol', 'Fantasía', 'Mundo abierto'],
   ARRAY['PC', 'PlayStation', 'Xbox', 'Switch'],
   '2015-05-19', 'CD Projekt Red',
   'Juego de rol de fantasía oscura donde el brujo Geralt de Rivia busca a su hija adoptiva. Un mundo abierto lleno de monstruos, decisiones morales y misiones secundarias.',
   ARRAY['Un jugador'], 65000000, 18),
  ('Super Mario Bros.', '/img/super-mario-bros.png', 'https://en.wikipedia.org/wiki/Super_Mario_Bros.', 88,
   ARRAY['Plataformas', 'Clásico'],
   ARRAY['NES'],
   '1985-09-13', 'Nintendo',
   'Clásico de plataformas en 2D donde Mario corre y salta por el Reino Champiñón para rescatar a la princesa. Popularizó los videojuegos de plataformas en todo el mundo.',
   ARRAY['Un jugador', 'Multijugador'], 58000000, 3);
