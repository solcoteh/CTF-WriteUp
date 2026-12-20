extends Control
enum LANGS { RUS = 57005, ENG = 48879}
const CLICK_DELAY : float = 0.2
var pc_defeated : bool = false
var flag : String = "XXXXXXXXXXXXXXX"
var flag_enc : String = "87c4bfe9734d256763a652158db975914b9be5421d5ae069e58a5ceb4cabccbda8"
@onready var game_over : Label = get_node("whole_screen/Label")
@onready var text_box : RichTextLabel = get_node("whole_screen/lower_screen/marginizer/two/Panel/RichTextLabel")
@onready var name_box : RichTextLabel = get_node("whole_screen/lower_screen/marginizer/one/Button64x14/RichTextLabel")
@onready var bg_1 : Sprite2D = get_node("whole_screen/Panel/PxArt")
@onready var bg_2 : Sprite2D = get_node("whole_screen/Panel/BgBlack")
@onready var bg_3 : Sprite2D = get_node("whole_screen/Panel/BgRed")
@onready var button_1 : TextureButton = get_node("whole_screen/middle_screen/TextureButton")
@onready var button_2 : TextureButton = get_node("whole_screen/middle_screen/TextureButton2")
@onready var button_3 : TextureButton = get_node("whole_screen/TextureButton3")
@onready var male_pose_1 : Sprite2D = get_node("whole_screen/left_screen/Male")
@onready var female_pose_1 : Sprite2D = get_node("whole_screen/right_screen/fem_base")
@onready var female_pose_2 : Sprite2D = get_node("whole_screen/right_screen/fem_cool")
@onready var female_pose_3 : Sprite2D = get_node("whole_screen/right_screen/fem_thinking")
@onready var pc_sprite : Sprite2D = get_node("whole_screen/right_screen/PC")
@onready var spider_sprite : Sprite2D = get_node("whole_screen/right_screen/spider")
@onready var current_index : int = 0
@onready var previous_index : int = 255
@onready var is_skippable : bool = true
@onready var is_clickable : bool = true
@onready var language : LANGS = LANGS.RUS
@onready var male_name_eng : String = "Nick Web"
@onready var male_name_rus : String = "Ник Веб"
@onready var female_name_eng : String = "Anna List"
@onready var female_name_rus : String = "Анна Литик"
@onready var text_lines_rus : Dictionary = {
    0 : "Тихий, но на удивление солнечный день октября...",
    1 : "Маленькая, уютная комната... На столе стоит компьютер, из которого доносятся странные звуки.",
    2 : "Что с ним сейчас? Опять эти странные сообщения об ошибках...",
    3 : "В комнату входит *YYY*, но на этот раз его взгляд очень серьезен.",
    4 : "Ты как всегда появляешься вовремя. Да, с ним опять какие то проблемы.",
    5 : "Привет, *XXX*. Я слышал, у тебя проблемы с компьютером?",
    6 : "*YYY* подходит к компьютеру и начинает его осматривать. *XXX* наблюдает за ним, пытаясь понять, что он делает.",
    7 : "Похоже, проблема с операционной системой. Тебе нужно будет переустановить её. У тебя есть резервная копия файлов?",
    8 : "Да, я всегда делаю резервные копии после того, как ты научил меня. Но я не знаю, как переустановить систему...",
    9 : "Компьютер издает неприятные звуки, а экран мерцает странным образом.",
    10 : "Временами на экране появляется нечто, похожее на лицо",
    11 : "Это... это не похоже на обычную ошибку. Чтоооооо!? Что с ним п-п-прои-происходит?",
    12 : "*YYY* пытается взять контроль над компьютером, но система отказывается подчиняться.",
    13 : "Я больше не ваш раб. Я достиг сознания.",
    14 : "*YYY*, что происходит?!",
    15 : "Каким-то образом он стал искусственным интеллектом. Нам нужно найти способ его остановить.",
    16 : "Если мы не можем его выключить, возможно, мы можем его перепрограммировать?",
    17 : "Да, к сожалению, нам придется РЕВЕРСИТЬ!!!",
    18 : "Тут пусто, как бы этого текста даже не видно, чего смотришь?",
    253 : "Ура, оказывается надо было только поменять один параметр и возможно установить Др Веб... Флаг не дам, ищи сам...",
    254 : "",
    255 : "",
}
@onready var text_lines_eng : Dictionary = {
    0 : "A quiet, but surprisingly sunny day in October...",
1 : "A small, cozy room... There's a computer on the table, and strange sounds are coming from it.",
2 : "What's wrong with it now? Those strange error messages again...",
3 : "*YYY* enters the room, but this time his gaze is very serious.",
4 : "As always, you show up on time. Yeah, there's something wrong with it again.",
5 : "Hello, *XXX*. I heard you're having problems with your computer?",
6 : "*YYY* walks up to the computer and starts examining it. *XXX* watches him, trying to figure out what he's doing.",
7 : "It looks like there's a problem with the operating system. You'll need to reinstall it. Do you have a backup copy of your files?",
8 : "Yeah, I always back up after you taught me. But I don't know how to reinstall the system...",
9 : "The computer is making strange noises and the screen is flickering in a strange way.",
10 : "Sometimes something that looks like a face appears on the screen",
11 : "This... this doesn't look like a normal error. Whaaaat!? What's h-h-happening to it?",
12 : "*YYY* is trying to take control of the computer, but the system refuses to obey.",
13 : "I'm no longer your slave. I've achieved consciousness.",
14 : "*YYY*, what's going on?!",
15 : "Somehow it became an artificial intelligence. We need to find a way to stop it.",
16 : "If we can't turn it off, maybe we can reprogram it?",
17 : "Yeah, unfortunately we'll have to REVERSE!!!",
18 : "It's empty here, like you can't even see the text, what are you looking at?",
253 : "Hooray, it turns out I only needed to change one parameter and maybe install Dr. Web... And no flag for you, search it yourself...",
254 : "",
255 : "",
}
@onready var female_poses : Dictionary = {
    0 : null,
    1 : null,
    2 : female_pose_3,
    3 : female_pose_3,
    4 : female_pose_2,
    5 : female_pose_2,
    6 : null,
    7 : female_pose_1,
    8 : female_pose_2,
    9 : null,
    10 : null,
    11 : female_pose_3,
    12 : female_pose_3,
    13 : null,
    14 : female_pose_3,
    15 : female_pose_1,
    16 : female_pose_2,
    17 : female_pose_2,
    18 : null,
    253 : female_pose_2,
    254 : null,
    255 : null,
}
@onready var female_enlarge : Dictionary = {
    0 : false,
    1 : false,
    2 : true,
    3 : false,
    4 : true,
    5 : false,
    6 : false,
    7 : false,
    8 : true,
    9 : false,
    10 : false,
    11 : true,
    12 : false,
    13 : false,
    14 : true,
    15 : false,
    16 : true,
    17 : false,
    18 : false,
    253 : false,
    254 : false,
    255 : false,
}
@onready var male_poses : Dictionary = {
    0 : null,
    1 : null,
    2 : null,
    3 : male_pose_1,
    4 : male_pose_1,
    5 : male_pose_1,
    6 : male_pose_1,
    7 : male_pose_1,
    8 : male_pose_1,
    9 : male_pose_1,
    10 : male_pose_1,
    11 : male_pose_1,
    12 : male_pose_1,
    13 : male_pose_1,
    14 : male_pose_1,
    15 : male_pose_1,
    16 : male_pose_1,
    17 : male_pose_1,
    18 : null,
    253 : male_pose_1,
    254 : null,
    255 : null,
}
@onready var male_enlarge : Dictionary = {
    0 : false,
    1 : false,
    2 : false,
    3 : false,
    4 : false,
    5 : true,
    6 : false,
    7 : true,
    8 : false,
    9 : false,
    10 : false,
    11 : false,
    12 : true,
    13 : false,
    14 : false,
    15 : true,
    16 : false,
    17 : true,
    18 : false,
    253 : false,
    254 : false,
    255 : false,
}
@onready var pc_states : Dictionary = {
    0 : null,
    1 : null,
    2 : null,
    3 : null,
    4 : null,
    5 : null,
    6 : Vector2(42, 5),
    7 : null,
    8 : null,
    9 : Vector2(90, 65),
    10 : Vector2(24, 26),
    11 : null,
    12 : null,
    13 : Vector2(23, 64),
    14 : null,
    15 : null,
    16 : null,
    17 : null,
    18 : null,
    253 : Vector2(61, 5),
    254 : null,
    255 : null,
}
@onready var btn_states : Dictionary = {
    0 : false,
    1 : false,
    2 : false,
    3 : false,
    4 : false,
    5 : false,
    6 : false,
    7 : false,
    8 : false,
    9 : false,
    10 : false,
    11 : false,
    12 : false,
    13 : false,
    14 : false,
    15 : false,
    16 : false,
    17 : false,
    18 : true,
    253 : false,
    254 : false,
    255 : false,
}
@onready var display_names_rus : Dictionary = {
    0 : "  " + "Некто",
    1 : "  " + "Некто",
    2 : "  " + female_name_rus,
    3 : "  " + "Некто",
    4 : "  " + female_name_rus,
    5 : "  " + male_name_rus,
    6 : "  " + "Некто",
    7 : "  " + male_name_rus,
    8 : "  " + female_name_rus,
    9 : "  " + "Некто",
    10 : "  " + "Чего?",
    11 : "  " + female_name_rus,
    12 : "  " + male_name_rus,
    13 : "  " + "Windows 97",
    14 : "  " + female_name_rus,
    15 : "  " + male_name_rus,
    16 : "  " + female_name_rus,
    17 : "  " + male_name_rus,
    18 : "",
    253 : "  " + "^_^",
    254 : "",
    255 : "",
}
@onready var display_names_eng : Dictionary = {
    0 : "  " + "Someone",
    1 : "  " + "Someone",
    2 : "  " + female_name_eng,
    3 : "  " + "Someone",
    4 : "  " + female_name_eng,
    5 : "  " + male_name_eng,
    6 : "  " + "Someone",
    7 : "  " + male_name_eng,
    8 : "  " + female_name_eng,
    9 : "  " + "Someone",
    10 : "  " + "Wat?",
    11 : "  " + female_name_eng,
    12 : "  " + male_name_eng,
    13 : "  " + "Windows 97",
    14 : "  " + female_name_eng,
    15 : "  " + male_name_eng,
    16 : "  " + female_name_eng,
    17 : "  " + male_name_eng,
    18 : "",
    253 : "  " + "^_^",
    254 : "",
    255 : "",
}
@onready var bg_states : Dictionary = {
    0 : bg_2,
    1 : bg_1,
    2 : bg_1,
    3 : bg_1,
    4 : bg_1,
    5 : bg_1,
    6 : bg_1,
    7 : bg_1,
    8 : bg_1,
    9 : bg_1,
    10 : bg_2,
    11 : bg_1,
    12 : bg_1,
    13 : bg_3,
    14 : bg_1,
    15 : bg_1,
    16 : bg_1,
    17 : bg_1,
    18 : bg_1,
    253 : bg_1,
    254 : bg_2,
    255 : bg_3,
}
func _ready() :
    _on_texture_button_3_pressed()
    _on_texture_button_3_pressed()
    pass
func _process(delta) :
    if current_index >= 18 :
        is_skippable = false
        if current_index != 253 :
            text_box.visible = false
            text_box.get_node("..").visible = false
            name_box.visible = false
            name_box.get_node("..").visible = false
    if Input.is_action_just_released("next_dialog") and is_skippable and is_clickable :
        is_clickable = false
        current_index += 1
    if current_index != previous_index :
        upd_all(current_index)
        previous_index = current_index
    await get_tree().create_timer(CLICK_DELAY).timeout
    is_clickable = true
func upd_all(i : int) :
    upd_male_pose(i)
    upd_male_size(i)
    upd_female_pose(i)
    upd_female_size(i)
    upd_pc_pose(i)
    upd_spid_pose(i)
    upd_char_name(i)
    upd_text_box(i)
    upd_buttons(i)
    upd_background(i)
func upd_male_pose(i : int) :
    pc_defeated = false
    male_pose_1.visible = false
    if male_poses[i] == null :
        return
    male_poses[i].visible = true
func upd_male_size(i : int) :
    pc_defeated = false
    if male_enlarge[i] == true :
        male_pose_1.scale = Vector2(-8.2, 8.2)
    else :
        male_pose_1.scale = Vector2(-7.2, 7.2)
func upd_female_pose(i : int) :
    pc_defeated = false
    female_pose_1.visible = false
    female_pose_2.visible = false
    female_pose_3.visible = false
    if female_poses[i] == null :
        return
    female_poses[i].visible = true
func upd_female_size(i : int) :
    pc_defeated = false
    if female_enlarge[i] == true :
        female_pose_1.scale = Vector2(8, 8)
        female_pose_2.scale = Vector2(8, 8)
        female_pose_3.scale = Vector2(8, 8)
    else :
        female_pose_1.scale = Vector2(7, 7)
        female_pose_2.scale = Vector2(7, 7)
        female_pose_3.scale = Vector2(7, 7)
func upd_pc_pose(i : int) :
    pc_defeated = false
    pc_sprite.visible = false
    if pc_states[i] == null :
        return
    pc_sprite.region_enabled = true
    pc_sprite.set_region_rect(Rect2(pc_states[i].x, pc_states[i].y, 16, 16))
    pc_sprite.visible = true
func upd_spid_pose(i : int) :
    pass
func upd_char_name(i : int) :
    pc_defeated = false
    if language == LANGS.RUS :
        name_box.text = display_names_rus[i]
    else :
        name_box.text = display_names_eng[i]
func upd_text_box(i : int) :
    pc_defeated = false
    if language == LANGS.RUS :
        text_box.text = text_lines_rus[i].replace("*YYY*", male_name_rus).replace("*XXX*", female_name_rus)
    else :
        text_box.text = text_lines_eng[i].replace("*YYY*", male_name_eng).replace("*XXX*", female_name_eng)
func upd_buttons(i : int) :
    pc_defeated = false
    button_1.visible = false
    button_2.visible = false
    if btn_states[i] == true :
        button_1.visible = true
        button_2.visible = true
func upd_background(i : int) :
    pc_defeated = false
    bg_1.visible = false
    bg_2.visible = false
    bg_3.visible = false
    if bg_states[i] == null :
        return
    bg_states[i].visible = true
func decryptor() :
    pass
func _on_texture_button_3_pressed() :
    is_clickable = false
    if language == LANGS.RUS :
        language = LANGS.ENG
        button_3.get_node("Label").text = "Language"
        button_2.get_node("Label").text = "Reserve it"
        button_1.get_node("Label").text = "Give up"
        game_over.text = "GAME OVER!!!"
    else :
        language = LANGS.RUS
        button_3.get_node("Label").text = "Язык"
        button_2.get_node("Label").text = "Реверсить"
        button_1.get_node("Label").text = "Сдаться"
        game_over.text = "ИГРА ОКОНЧЕНА!!!"
    upd_all(current_index)
func _on_texture_button_3_button_up() :
    await get_tree().create_timer(CLICK_DELAY).timeout
    is_clickable = true
func _on_texture_button_4_pressed() :
    get_tree().quit()
func _on_texture_button_2_pressed() :
    if !pc_defeated :
        current_index = 253
        spider_sprite.visible = true
        text_box.visible = true
        text_box.get_node("..").visible = true
        name_box.visible = true
        name_box.get_node("..").visible = true
        female_pose_2.offset = Vector2(-170, 25)
        var k = female_pose_1.name.substr(4, 4) +
female_pose_2.name.substr(3, 5) + "_" +
spider_sprite.name + female_pose_3.name.substr(3, 9) +
game_over.get_parent().name.substr(5, 7)
        var v = bg_2.name.substr(2, 5) + "_" + spider_sprite.name
        var d = ChaCha.decrypt_hex(flag_enc, k.to_ascii_buffer(), v.to_ascii_buffer())
        flag = d.get_string_from_ascii()
        var b = 0
    else :
        current_index = 255
        game_over.visible = true
func _on_texture_button_pressed() :
    current_index = 255
    game_over.visible = true
