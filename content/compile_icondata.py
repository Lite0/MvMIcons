import os

iconDataExtra = {
	"blimp2_lite"                   : { "author" : "lite", "tags" : "tank" },
	"blimp2_red_lite"               : { "author" : "lite", "tags" : "tank" },
	"blimp2_vac_blast_lite"         : { "author" : "lite", "tags" : "tank vaccinator" },
	"blimp2_vac_bullet_lite"        : { "author" : "lite", "tags" : "tank vaccinator" },
	"blimp2_vac_fire_lite"          : { "author" : "lite", "tags" : "tank vaccinator" },
	"blimp2_vac_trio_lite"          : { "author" : "lite", "tags" : "tank vaccinator" },
	"blu2_lite"                     : { "author" : "lite", "tags" : "blue" },
	"cash_lite"                     : { "author" : "lite", "tags" : "money currency dollar symbol" },
	"citizencane_lite"              : { "author" : "lite", "tags" : "hat allclass" },
	"core_nys"                      : { "author" : "Not Your Sagittarius", "tags" : "intel" },
	"core_red_nys"                  : { "author" : "Not Your Sagittarius", "tags" : "intel" },
	"crossingguard_lite"            : { "author" : "lite", "tags" : "multiclass melee" },
	"crowbar_lite"                  : { "author" : "lite", "tags" : "multiclass melee" },
	"dead2_lite"                    : { "author" : "lite", "tags" : "head skeleton skull zombie" },
	"dead_lite"                     : { "author" : "lite", "tags" : "head skeleton skull zombie" },
	"demoknight_festive_lite"       : { "author" : "lite", "tags" : "sword melee eyelander" },
	"demoknight_headtaker_nys"      : { "author" : "Not Your Sagittarius", "tags" : "sword melee horseless_headless_horsemanns_headtaker" },
	"demoknight_persian_nys"        : { "author" : "Not Your Sagittarius", "tags" : "sword melee" },
	"demoknight_skullcutter_lite"   : { "author" : "lite", "tags" : "sword melee" },
	"demo_bicorne_lite"             : { "author" : "lite", "tags" : "hat buccaneers" },
	"demo_bottle_lite"              : { "author" : "lite", "tags" : "melee" },
	"demo_caber_nys"                : { "author" : "Not Your Sagittarius", "tags" : "melee" },
	"demo_explode_lite"             : { "author" : "lite", "tags" : "loose_cannon overload primary" },
	"demoknight_golden_lite"        : { "author" : "lite", "tags" : "sword melee australium" },
	"demo_head_nys"                 : { "author" : "Not Your Sagittarius", "tags" : "boss bot" },
	"demo_loch_nys"                 : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"demo_splendid_lite"            : { "author" : "lite", "tags" : "secondary shield" },
	"demo_sticky_daan"              : { "author" : "DaanBox", "tags" : "secondary" },
	"demo_targe_nys"                : { "author" : "Not Your Sagittarius", "tags" : "secondary shield chargin_targe" },
	"demo_zombie_nys"               : { "author" : "Not Your Sagittarius", "tags" : "head charger superfist" },
	"dispenser_lite"                : { "author" : "lite", "tags" : "building" },
	"engineer_beepman_nys"          : { "author" : "Not Your Sagittarius", "tags" : "hat head boss" },
	"engineer_beepman_red_nys"      : { "author" : "Not Your Sagittarius", "tags" : "hat head boss" },
	"engineer_frontier_justice_nys" : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"engineer_gazer_lite"           : { "author" : "lite", "tags" : "gamma_gazer secondary" },
	"engineer_jag_lite"             : { "author" : "lite", "tags" : "melee" },
	"engineer_ranger_nys"           : { "author" : "Not Your Sagittarius", "tags" : "primary rescue_ranger" },
	"engineer_shortcircuit_lite"    : { "author" : "lite", "tags" : "secondary" },
	"engineer_widowmaker_nys"       : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"engineer_wrangler_lite"        : { "author" : "lite", "tags" : "secondary" },
	"ghostship2_lite"               : { "author" : "lite", "tags" : "tank" },
	"ghostship_lite"                : { "author" : "lite", "tags" : "tank" },
	"ghost_lite"                    : { "author" : "lite", "tags" : "" },
	"grapple_nys"                   : { "author" : "Not Your Sagittarius", "tags" : "action" },
	"gry_lite"                      : { "author" : "lite", "tags" : "team" },
	"ham_lite"                      : { "author" : "lite", "tags" : "melee multiclass" },
	"headprize_lite"                : { "author" : "lite", "tags" : "hat head boss" },
	"heavy_accurate_lite"           : { "author" : "lite", "tags" : "tomislav primary precise precision" },
	"heavy_aztec_sntr"              : { "author" : "Sntr", "tags" : "hat head boss" },
	"heavy_bomber_lite"             : { "author" : "lite", "tags" : "secondary bolshevik_bomber" },
	"heavy_brass_nys"               : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"heavy_breadbite_nys"           : { "author" : "Not Your Sagittarius", "tags" : "melee" },
	"heavy_champ_rock_lite"         : { "author" : "lite", "tags" : "melee killing_gloves_of_boxing" },
	"heavy_commando_sntr"           : { "author" : "Sntr", "tags" : "hat head boss" },
	"heavy_dalokohs_lite"           : { "author" : "lite", "tags" : "secondary" },
	"heavy_eviction_nys"            : { "author" : "Not Your Sagittarius", "tags" : "melee" },
	"heavy_family_business_lite"    : { "author" : "lite", "tags" : "secondary" },
	"heavy_fists_nys"               : { "author" : "Not Your Sagittarius", "tags" : "melee stock" },
	"heavy_head_nys"                : { "author" : "Not Your Sagittarius", "tags" : "boss bot" },
	"heavy_heater_nys"              : { "author" : "Not Your Sagittarius", "tags" : "primary huo_long_heater ring" },
	"heavy_natascha_nys"            : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"heavy_robosandvich_nys"        : { "author" : "Not Your Sagittarius", "tags" : "secondary" },
	"heavy_sandvich2_nys"           : { "author" : "Not Your Sagittarius", "tags" : "secondary" },
	"heavy_shotgun_accurate_lite"   : { "author" : "lite", "tags" : "precise precision" },
	"heavy_shotgun_buff_lite"       : { "author" : "lite", "tags" : "secondary banner" },
	"heavy_shotgun_burst_lite"      : { "author" : "lite", "tags" : "secondary multi" },
	"heavy_steak_lite"              : { "author" : "lite", "tags" : "secondary" },
	"heavy_stoopid_lite"            : { "author" : "lite", "tags" : "head face meme" },
	"heavy_thanos_nys"              : { "author" : "Not Your Sagittarius", "tags" : "melee meme steelfist gem stone gauntlet" },
	"helicopter2_nys"               : { "author" : "Not Your Sagittarius", "tags" : "tank" },
	"helicopter2_red_nys"           : { "author" : "Not Your Sagittarius", "tags" : "tank" },
	"machete_lite"                  : { "author" : "lite", "tags" : "melee prinny_machete" },
	"mallet_lite"                   : { "author" : "lite", "tags" : "melee necro_smasher hammer" },
	"medic_angel_nys"               : { "author" : "Not Your Sagittarius", "tags" : "secondary boss" },
	"medic_homing_nys"              : { "author" : "Not Your Sagittarius", "tags" : "secondary" },
	"medic_injector_lite"           : { "author" : "lite", "tags" : "melee hypodermic_injector" },
	"medic_kritz_lite"              : { "author" : "lite", "tags" : "secondary crit" },
	"medic_pop_eyes"                : { "author" : "pametome", "tags" : "secondary uber" },
	"medic_vac_blast_fire_lite"     : { "author" : "lite", "tags" : "secondary vaccinator" },
	"medic_vac_blast_lite"          : { "author" : "lite", "tags" : "secondary vaccinator" },
	"medic_vac_bullet_blast_lite"   : { "author" : "lite", "tags" : "secondary vaccinator" },
	"medic_vac_bullet_lite"         : { "author" : "lite", "tags" : "secondary vaccinator" },
	"medic_vac_fire_bullet_lite"    : { "author" : "lite", "tags" : "secondary vaccinator" },
	"medic_vac_fire_lite"           : { "author" : "lite", "tags" : "secondary vaccinator" },
	"medic_vac_trio_nys"            : { "author" : "Not Your Sagittarius", "tags" : "secondary vaccinator" },
	"medic_vitasaw2_nys"            : { "author" : "Not Your Sagittarius", "tags" : "melee" },
	"mini_sentry_nys"               : { "author" : "Not Your Sagittarius", "tags" : "building" },
	"monoculus_nys"                 : { "author" : "Not Your Sagittarius", "tags" : "halloween boss head" },
	"objector_lite"                 : { "author" : "lite", "tags" : "melee sign" },
	"paintrain_lite"                : { "author" : "lite", "tags" : "melee" },
	"pan_golden_lite"               : { "author" : "lite", "tags" : "melee australium" },
	"pan_lite"                      : { "author" : "lite", "tags" : "melee" },
	"path_blu_lite"                 : { "author" : "lite", "tags" : "bomb sign" },
	"path_random_lite"              : { "author" : "lite", "tags" : "bomb sign" },
	"path_red_lite"                 : { "author" : "lite", "tags" : "bomb sign" },
	"payload_bomb_nys"              : { "author" : "Not Your Sagittarius", "tags" : "cart" },
	"payload_bomb_red_nys"          : { "author" : "Not Your Sagittarius", "tags" : "cart" },
	"payload_nys"                   : { "author" : "Not Your Sagittarius", "tags" : "cart" },
	"payload_red_nys"               : { "author" : "Not Your Sagittarius", "tags" : "cart" },
	"potion_trap_lite"              : { "author" : "lite", "tags" : "poison" },
	"powerup_agility_lite"          : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_haste_lite"            : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_king_lite"             : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_knockout_lite"         : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_nova_lite"             : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_plague_lite"           : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_precision_lite"        : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_reflect_lite"          : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_regen_lite"            : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_resist_lite"           : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_strength_lite"         : { "author" : "lite", "tags" : "rune mannpower" },
	"powerup_vampire_lite"          : { "author" : "lite", "tags" : "rune mannpower" },
	"pyro_backburner_nys"           : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"pyro_backscratcher_lite"       : { "author" : "lite", "tags" : "melee" },
	"pyro_creaturesgrin_nys"        : { "author" : "Not Your Sagittarius", "tags" : "hat head zombie" },
	"pyro_detonator_lite"           : { "author" : "lite", "tags" : "secondary" },
	"pyro_dragons_fury_swordstone"  : { "author" : "Swordstone", "tags" : "primary" },
	"pyro_fireaxe_lite"             : { "author" : "lite", "tags" : "melee" },
	"pyro_flare_homing_lite"        : { "author" : "lite", "tags" : "secondary" },
	"pyro_flare_rain_nys"           : { "author" : "Not Your Sagittarius", "tags" : "secondary barrage" },
	"pyro_gas_lite"                 : { "author" : "lite", "tags" : "secondary" },
	"pyro_gibus_nys"                : { "author" : "Not Your Sagittarius", "tags" : "hat boss" },
	"pyro_homewrecker_lite"         : { "author" : "lite", "tags" : "melee sledgehammer" },
	"pyro_lighter_lite"             : { "author" : "lite", "tags" : "boss" },
	"pyro_lollichop_lite"           : { "author" : "lite", "tags" : "melee" },
	"pyro_neon_lite"                : { "author" : "lite", "tags" : "melee" },
	"pyro_reflect_daan"             : { "author" : "DaanBox", "tags" : "primary airblast deflect" },
	"pyro_ricochet_nys"             : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"pyro_thruster_lite"            : { "author" : "lite", "tags" : "secondary" },
	"random_lite"                   : { "author" : "lite", "tags" : "team question" },
	"red2_lite"                     : { "author" : "lite", "tags" : "team" },
	"robo_gibus_nys"                : { "author" : "Not Your Sagittarius", "tags" : "hat boss" },
	"saw_nys"                       : { "author" : "Not Your Sagittarius", "tags" : "" },
	"saxtron_hale_nys"              : { "author" : "Not Your Sagittarius", "tags" : "head boss saxton" },
	"scout_backscatter_lite"        : { "author" : "lite", "tags" : "primary" },
	"scout_batsaber_nys"            : { "author" : "Not Your Sagittarius", "tags" : "melee" },
	"scout_bat_nys"                 : { "author" : "Not Your Sagittarius", "tags" : "melee" },
	"scout_blaster_nys"             : { "author" : "Not Your Sagittarius", "tags" : "primary baby_faces_blaster" },
	"scout_cane_heal_lite"          : { "author" : "lite", "tags" : "melee candy_cane" },
	"scout_cane_lite"               : { "author" : "lite", "tags" : "melee candy_cane" },
	"scout_capper_nys"              : { "author" : "Not Your Sagittarius", "tags" : "secondary c.a.p.p.e.r" },
	"scout_face_nys"                : { "author" : "Not Your Sagittarius", "tags" : "head meme" },
	"scout_fish_nys"                : { "author" : "Not Your Sagittarius", "tags" : "melee holy_mackerel" },
	"scout_handcraft_lite"          : { "author" : "lite", "tags" : "hat head boss hephaistos" },
	"scout_headhunter_nys"          : { "author" : "Not Your Sagittarius", "tags" : "zombie head scunter" },
	"scout_killerbee_nys"           : { "author" : "Not Your Sagittarius", "tags" : "primary scattergun stock warpaint wasp bumble" },
	"scout_nailgun_lite"            : { "author" : "lite", "tags" : "primary syringe" },
	"scout_pistol_nys"              : { "author" : "Not Your Sagittarius", "tags" : "secondary stock" },
	"scout_pocketpistol_heal_lite"  : { "author" : "lite", "tags" : "secondary pretty_boys" },
	"scout_pocketpistol_lite"       : { "author" : "lite", "tags" : "secondary pretty_boys" },
	"scout_stun_burstfire_nys"      : { "author" : "Not Your Sagittarius", "tags" : "melee sandman multi" },
	"scout_sunstick_swordstone"     : { "author" : "Swordstone", "tags" : "melee sun-on-a-stick" },
	"scout_threerune_daan"          : { "author" : "DaanBox", "tags" : "melee" },
	"scout_winger_lite"             : { "author" : "lite", "tags" : "secondary" },
	"scout_wrap_lite"               : { "author" : "lite", "tags" : "melee" },
	"sentry_lvl2_lite"              : { "author" : "lite", "tags" : "building" },
	"sentry_lvl3_lite"              : { "author" : "lite", "tags" : "building" },
	"sentry_nys"                    : { "author" : "Not Your Sagittarius", "tags" : "building" },
	"shotgun_panic_lite"            : { "author" : "lite", "tags" : "primary secondary" },
	"shotgun_reserve_lite"          : { "author" : "lite", "tags" : "secondary" },
	"shotgun_thumper_lite"          : { "author" : "lite", "tags" : "secondary" },
	"sniper_bow_homing_lite"        : { "author" : "lite", "tags" : "primary huntsman" },
	"sniper_bow_multi_homing_lite"  : { "author" : "lite", "tags" : "primary huntsman burstfire" },
	"sniper_brick_lite"             : { "author" : "lite", "tags" : "secondary" },
	"sniper_bushwacka_lite"         : { "author" : "lite", "tags" : "melee" },
	"sniper_kukri_lite"             : { "author" : "lite", "tags" : "melee club" },
	"sniper_machina2_nys"           : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"sniper_smg_lite"               : { "author" : "lite", "tags" : "secondary" },
	"sniper_smoker_nys"             : { "author" : "Not Your Sagittarius", "tags" : "head zombie" },
	"soldier_airstrike_lite"        : { "author" : "lite", "tags" : "primary" },
	"soldier_barrage_homing_nys"    : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"soldier_battlebob_sntr"        : { "author" : "Sntr", "tags" : "head hat boss" },
	"soldier_bedouin_lite"          : { "author" : "lite", "tags" : "head hat boss" },
	"soldier_bison_daan"            : { "author" : "DaanBox", "tags" : "secondary" },
	"soldier_bison_homing_lite"     : { "author" : "lite", "tags" : "secondary" },
	"soldier_blackbox_homing_nys"   : { "author" : "Not Your Sagittarius", "tags" : "primary burst" },
	"soldier_burstfire_homing_nys"  : { "author" : "Not Your Sagittarius", "tags" : "primary multi" },
	"soldier_directhit_lite"        : { "author" : "lite", "tags" : "primary accurate precise precision" },
	"soldier_equalizer_lite"        : { "author" : "lite", "tags" : "melee pickaxe" },
	"soldier_escapeplan_lite"       : { "author" : "lite", "tags" : "melee pickaxe" },
	"soldier_explode_lite"          : { "author" : "lite", "tags" : "primary beggars_bazooka overload" },
	"soldier_head_human_nys"        : { "author" : "Not Your Sagittarius", "tags" : "boss" },
	"soldier_head_nys"              : { "author" : "Not Your Sagittarius", "tags" : "boss bot" },
	"soldier_hellmet_lite"          : { "author" : "lite", "tags" : "hat boss" },
	"soldier_homing_nys"            : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"soldier_pocket_lite"           : { "author" : "lite", "tags" : "primary medic" },
	"soldier_rocketrain_homing_nys" : { "author" : "Not Your Sagittarius", "tags" : "primary barrage" },
	"soldier_shovel_nys"            : { "author" : "Not Your Sagittarius", "tags" : "melee stock" },
	"soldier_spammer_homing_nys"    : { "author" : "Not Your Sagittarius", "tags" : "primary rapidfire infinite" },
	"soldier_wasp_lite"             : { "author" : "lite", "tags" : "primary w.a.s.p." },
	"soldier_whip_lite"             : { "author" : "lite", "tags" : "melee disciplinary_action" },
	"spellbook_lite"                : { "author" : "lite", "tags" : "action" },
	"spy_ambassador_lite"           : { "author" : "lite", "tags" : "primary" },
	"spy_enforcer_nys"              : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"spy_letranger_nys"             : { "author" : "Not Your Sagittarius", "tags" : "primary" },
	"spy_nohmercy_nys"              : { "author" : "Not Your Sagittarius", "tags" : "hat boss" },
	"spy_revolver_lite"             : { "author" : "lite", "tags" : "primary" },
	"tank_cart_eyes"                : { "author" : "pametome", "tags" : "frontline payload" },
	"tank_red2_lite"                : { "author" : "lite", "tags" : "" },
	"tank_uber_lite"                : { "author" : "lite", "tags" : "" },
	"tank_vac_blast_lite"           : { "author" : "lite", "tags" : "vaccinator" },
	"tank_vac_bullet_lite"          : { "author" : "lite", "tags" : "vaccinator" },
	"tank_vac_fire_lite"            : { "author" : "lite", "tags" : "vaccinator" },
	"tank_vac_melee_lite"           : { "author" : "lite", "tags" : "vaccinator" },
	"tank_vac_trio_lite"            : { "author" : "lite", "tags" : "vaccinator" },
	"tf2_v2_lite"                   : { "author" : "lite", "tags" : "class logo icon" },
	"timer2_lite"                   : { "author" : "lite", "tags" : "clock countdown" },
	"van_lite"                      : { "author" : "lite", "tags" : "tank vehicle" },
	"wheelofdoom_random_lite"       : { "author" : "lite", "tags" : "wheeloffate wheeloffortune spell" }
}
iconData = []

subIconDataExtra = {
	"accurate"      : { "author" : "lite", "tags" : "tomislav direct_hit loch precision precise" },
	"ally"          : { "author" : "lite", "tags" : "red team" },
	"allyblu"       : { "author" : "lite", "tags" : "team" },
	"allygry"       : { "author" : "lite", "tags" : "team" },
	"ammocan"       : { "author" : "lite", "tags" : "canteen action" },
	"armored"       : { "author" : "Not Your Sagittarius", "tags" : "shield" },
	"atom"          : { "author" : "lite", "tags" : "phlog cow_manger bison pomson laser" },
	"backup"        : { "author" : "Valve", "tags" : "battalions banner flag" },
	"blast"         : { "author" : "Valve", "tags" : "push knockback liberty_launcher" },
	"bleed"         : { "author" : "lite", "tags" : "" },
	"bolt"          : { "author" : "lite", "tags" : "flash quick lightning" },
	"booster"       : { "author" : "lite", "tags" : "cok critonkill" },
	"buff"          : { "author" : "Valve", "tags" : "banner flag" },
	"buildcan"      : { "author" : "lite", "tags" : "canteen action" },
	"conch"         : { "author" : "Valve", "tags" : "banner flag" },
	"critcan"       : { "author" : "lite", "tags" : "canteen action" },
	"eoi"           : { "author" : "lite", "tags" : "explode_on_ignite gas explode" },
	"explode"       : { "author" : "lite", "tags" : "overload beggars_bazooka loose_cannon" },
	"fire"          : { "author" : "Valve", "tags" : "ignite flame" },
	"grapple"       : { "author" : "Not Your Sagittarius", "tags" : "" },
	"heal"          : { "author" : "Valve", "tags" : "hok" },
	"hyper"         : { "author" : "lite", "tags" : "" },
	"jarate"        : { "author" : "lite", "tags" : "" },
	"jumper"        : { "author" : "lite", "tags" : "mantreads rocket_jumper sticky_jumper" },
	"king"          : { "author" : "Valve", "tags" : "crown hat" },
	"mark"          : { "author" : "lite", "tags" : "minicrit" },
	"milk"          : { "author" : "lite", "tags" : "mad_milk" },
	"nuke"          : { "author" : "lite", "tags" : "atomic" },
	"para"          : { "author" : "Not Your Sagittarius", "tags" : "base_jumper b.a.s.e." },
	"penetrate"     : { "author" : "lite", "tags" : "projectile_penetration" },
	"recallcan"     : { "author" : "lite", "tags" : "canteen action" },
	"ricochet"      : { "author" : "Not Your Sagittarius", "tags" : "pyro fire flame" },
	"ring"          : { "author" : "lite", "tags" : "huo_long_heater fire flame" },
	"saw"           : { "author" : "Not Your Sagittarius", "tags" : "" },
	"shield"        : { "author" : "lite", "tags" : "projectile_shield" },
	"shield_alt"    : { "author" : "lite", "tags" : "projectile_shield" },
	"slow"          : { "author" : "Not Your Sagittarius", "tags" : "natascha" },
	"sophisticated" : { "author" : "lite", "tags" : "gear" },
	"spammer"       : { "author" : "Valve", "tags" : "rapidfire" },
	"tele"          : { "author" : "Valve", "tags" : "" },
	"tele2"         : { "author" : "Valve", "tags" : "" },
	"ubercan"       : { "author" : "lite", "tags" : "canteen action" },
	"zap"           : { "author" : "lite", "tags" : "laser" },
}
subIconData = []

path = os.path.dirname(__file__)

with os.scandir(os.path.join(path, "icons")) as folder:
	for entry in folder:
		if entry.is_file() and entry.name.endswith('.vmt'):
			with open(entry.path, "rt") as file:
				for line in file:
					startindex = line.find("leaderboard_class_")
					if startindex == -1:
						continue
					endindex = line.find('"', startindex)
					name     = entry.name[18 : -4]
					base     = line[startindex + 18 : endindex]
					if base in iconDataExtra:
						extraData = iconDataExtra[base]
						iconData.append({
							"name"   : name,
							"base"   : base,
							"author" : extraData["author"],
							"tags"   : extraData["tags"]
						})
					else:
						iconData.append({
							"name" : name,
							"base" : base,
						})

with os.scandir(os.path.join(path, "subicons")) as folder:
	for entry in folder:
		if entry.is_file():
			name = entry.name[0 : -4]
			if name in subIconDataExtra:
				extraData = subIconDataExtra[name]
				subIconData.append({
					"name"   : name,
					"author" : extraData["author"],
					"tags"   : extraData["tags"]
				})
			else:
				subIconData.append({
					"name" : name
				})

def writetext(name, datatable):
	text      = f"const {name} = [\n"
	indexIcon = 0
	for table in datatable:
		text += ",\n\t{ " if indexIcon > 0 else "\t{ "
		indexData = 0
		for key in table:
			text    += f"{", " if indexData > 0 else ""}{key} : \"{table[key]}\""
			indexData += 1
		text    += " }"
		indexIcon += 1
	text += "\n]"
	return text

output = writetext("iconData", iconData)
output += "\n\n"
output += writetext("subIconData", subIconData)

with open(os.path.join(path, "mvmicons_icondata.js"), "w", encoding="utf-8") as file:
	file.write(output)

