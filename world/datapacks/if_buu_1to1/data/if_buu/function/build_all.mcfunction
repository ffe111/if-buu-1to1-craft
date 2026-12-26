kill @e[type=minecraft:text_display,tag=if_buu_label]
function if_buu:01_site_road
function if_buu:02_structure
function if_buu:03_core
function if_buu:04_interiors
function if_buu:05_tower
function if_buu:06_podium
function if_buu:07_roof
function if_buu:09_campus_context
kill @e[type=minecraft:marker,tag=if_buu_origin]
summon minecraft:marker ~0 ~0 ~0 {Tags:["if_buu_origin"]}
function if_buu:init_openhouse
tellraw @a {"text":"[IF-BUU 1:1 v4.0] Built complete 1F-11F Faculty of Informatics 1:1!","color":"aqua"}
