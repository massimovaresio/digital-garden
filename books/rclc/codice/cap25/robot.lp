% Il dominio del robot e del pacco.
init(robot_a). init(pacco_b).
goal(pacco_a, vero).
azione(va_ab; va_ba; prendi_a; prendi_b; lascia_a; lascia_b).
pre(va_ab, robot_a, vero).  add(va_ab, robot_b).  del(va_ab, robot_a).
pre(va_ba, robot_b, vero).  add(va_ba, robot_a).  del(va_ba, robot_b).
pre(prendi_a, robot_a, vero). pre(prendi_a, pacco_a, vero). pre(prendi_a, in_mano, falso).
add(prendi_a, in_mano). del(prendi_a, pacco_a).
pre(prendi_b, robot_b, vero). pre(prendi_b, pacco_b, vero). pre(prendi_b, in_mano, falso).
add(prendi_b, in_mano). del(prendi_b, pacco_b).
pre(lascia_a, robot_a, vero). pre(lascia_a, in_mano, vero).
add(lascia_a, pacco_a). del(lascia_a, in_mano).
pre(lascia_b, robot_b, vero). pre(lascia_b, in_mano, vero).
add(lascia_b, pacco_b). del(lascia_b, in_mano).
