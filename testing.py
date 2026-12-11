from klasser import Player, Enemy
import title


# OBS! Följande kod är en testrun av player klassen! Edit: Ingen aning om det fortfarnade fungerar efter all uppdatering
me_player = Player("Natsuki", 100, 5)

me_player.take_hit(50.5)
me_player.grab_weapon(5)
me_player.eat_food(100)
me_player.grab_armour(100)
me_player.take_hit(200)
me_player.eat_food(30)


print("Är jag fortfarande vid liv?", me_player.is_alive())



me_player = Player("Kazuma", 100, 5)
that_enemy = Enemy("Yokai", 200, 10)

me_player.attack(that_enemy)
that_enemy.attack(me_player)









