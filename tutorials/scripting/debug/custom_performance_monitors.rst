.. _doc_custom_performance_monitors:

កម្មវិធីតាមដានដំណើរការផ្ទាល់ខ្លួន (Custom performance monitors)
================================================================

សេចក្តីផ្តើម
------------

ដូចដែលបានពន្យល់នៅក្នុងឯកសារ :ref:`doc_debugger_panel` Godot មានផ្ទាំងខាងក្រោម
**Debugger > Monitors** ដែលអនុញ្ញាតឱ្យតាមដានតម្លៃផ្សេងៗជាមួយនឹង
ក្រាហ្វដែលបង្ហាញពីការវិវត្តរបស់ពួកវាតាមពេលវេលា។ ទិន្នន័យសម្រាប់ក្រាហ្វទាំងនោះត្រូវបានទាញយក
ពី :ref:`class_Performance` singleton របស់ engine។

Godot អនុញ្ញាតឱ្យអ្នកប្រកាសតម្លៃផ្ទាល់ខ្លួនដើម្បីបង្ហាញនៅក្នុងផ្ទាំង Monitors។
ឧទាហរណ៍នៃករណីប្រើប្រាស់សម្រាប់កម្មវិធីតាមដានដំណើរការផ្ទាល់ខ្លួនរួមមាន៖

- ការបង្ហាញរង្វាស់ដំណើរការដែលជាក់លាក់ចំពោះគម្រោងរបស់អ្នក។ ឧទាហរណ៍
  នៅក្នុងហ្គេម voxel អ្នកអាចបង្កើតកម្មវិធីតាមដានដំណើរការដើម្បីតាមដាន
  ចំនួន chunks ដែលត្រូវបានផ្ទុករៀងរាល់វិនាទី។
- ការបង្ហាញរង្វាស់ក្នុងហ្គេមដែលមិនទាក់ទងដោយផ្ទាល់ទៅនឹងដំណើរការ ប៉ុន្តែ
  នៅតែមានប្រយោជន៍ក្នុងការគូរក្រាហ្វសម្រាប់គោលបំណងបំបាត់កំហុស (debugging)។ ឧទាហរណ៍ អ្នកអាច
  តាមដានចំនួនសត្រូវដែលមានវត្តមាននៅក្នុងហ្គេម ដើម្បីប្រាកដថាយន្តការបង្កើតសត្រូវ (spawning mechanic)
  របស់អ្នកដំណើរការដូចដែលបានគ្រោងទុក។

ការបង្កើតកម្មវិធីតាមដានដំណើរការផ្ទាល់ខ្លួន
------------------------------------------

នៅក្នុងឧទាហរណ៍នេះ យើងនឹងបង្កើតកម្មវិធីតាមដានដំណើរការផ្ទាល់ខ្លួនដើម្បីតាមដានថាតើមាន
សត្រូវប៉ុន្មាននាក់នៅក្នុងគម្រោងដែលកំពុងដំណើរការបច្ចុប្បន្ន។

Main scene មាន :ref:`class_Timer` node ដែលភ្ជាប់មកជាមួយ script ខាងក្រោម៖

::

    extends Timer


    func _ready():
        # The slash delimiter is used to determine the category of the monitor.
        # If there is no slash in the monitor name, a generic "Custom" category
        # will be used instead.
        Performance.add_custom_monitor("game/enemies", get_enemy_count)
        timeout.connect(_on_timeout)
        # Spawn 20 enemies per second.
        wait_time = 0.05
        start()


    func _on_timeout():
        var enemy = preload("res://enemy.tscn").instantiate()
        get_parent().add_child(enemy)


    # This function is called every time the performance monitor is queried
    # (this occurs once per second in the editor, more if called manually).
    # The function must return a number greater than or equal to 0 (int or float).
    func get_enemy_count():
        return get_tree().get_nodes_in_group("enemies").size()


Parameter ទីពីររបស់
:ref:`Performance.add_custom_monitor<class_Performance_method_add_custom_monitor>`
គឺជា :ref:`class_Callable`។

``enemy.tscn`` គឺជា scene ដែលមាន Node2D root node និង Timer child node។
Node2D មានភ្ជាប់មកជាមួយ script ខាងក្រោម៖

::

    extends Node2D


    func _ready():
        add_to_group("enemies")
        $Timer.timeout.connect(_on_timer_timeout)
        # Despawn enemies 2.5 seconds after they spawn.
        $Timer.wait_time = 2.5
        $Timer.start()


    func _on_timer_timeout():
        queue_free()

នៅក្នុងឧទាហរណ៍នេះ ដោយសារយើងបង្កើតសត្រូវ 20 នាក់ក្នុងមួយវិនាទី ហើយសត្រូវនីមួយៗបាត់ទៅវិញ
2.5 វិនាទីបន្ទាប់ពីពួកគេកើតឡើង យើងរំពឹងថាចំនួនសត្រូវដែលមានវត្តមាននៅក្នុង
scene នឹងមានស្ថេរភាពនៅត្រឹម 50។ យើងអាចប្រាកដអំពីរឿងនេះដោយមើលក្រាហ្វ។

ដើម្បីមើលក្រាហ្វដែលបង្កើតចេញពីកម្មវិធីតាមដានដំណើរការផ្ទាល់ខ្លួននេះ សូមដំណើរការគម្រោង
ប្តូរទៅ editor ខណៈពេលដែលគម្រោងកំពុងដំណើរការ ហើយបើក **Debugger >
Monitors** នៅផ្នែកខាងក្រោមនៃបង្អួច editor។ រំកិលចុះក្រោមទៅផ្នែក **Game** ដែលទើបមានថ្មី
ហើយធីក **Enemies**។ អ្នកគួរតែឃើញក្រាហ្វលេចឡើងដូចខាងក្រោម៖

.. figure:: img/custom_performance_monitors_graph_example.webp
   :align: center
   :alt: ក្រាហ្វគំរូនៅក្នុង editor ពីកម្មវិធីតាមដានដំណើរការផ្ទាល់ខ្លួន

   ក្រាហ្វគំរូនៅក្នុង editor ពីកម្មវិធីតាមដានដំណើរការផ្ទាល់ខ្លួន

.. note::

    កូដគ្រប់គ្រងកម្មវិធីតាមដានដំណើរការមិនចាំបាច់ត្រូវស្ថិតនៅក្នុង script ដូចគ្នាជាមួយ nodes
    ខ្លួនឯងនោះទេ។ អ្នកអាចជ្រើសរើសផ្លាស់ទីការចុះឈ្មោះកម្មវិធីតាមដានដំណើរការ និង getter function
    ទៅកាន់ :ref:`autoload <doc_singletons_autoload>` ជំនួសវិញ។

ការសាកសួរកម្មវិធីតាមដានដំណើរការនៅក្នុងគម្រោង
--------------------------------------------

ប្រសិនបើអ្នកចង់បង្ហាញតម្លៃនៃកម្មវិធីតាមដានដំណើរការនៅក្នុងបង្អួចនៃគម្រោងដែលកំពុងដំណើរការ
(ជាជាងនៅក្នុង editor) សូមប្រើ ``Performance.get_custom_monitor("category/name")``
ដើម្បីទាញយកតម្លៃនៃកម្មវិធីតាមដានផ្ទាល់ខ្លួន។ អ្នកអាចបង្ហាញតម្លៃដោយប្រើ :ref:`class_Label`,
:ref:`class_RichTextLabel`, :ref:`doc_custom_drawing_in_2d`, :ref:`doc_3d_text` ជាដើម។

វិធីសាស្ត្រនេះអាចត្រូវបានប្រើនៅក្នុងគម្រោងដែលបាន export ផងដែរ (ទាំង debug និង release mode)
ដែលអនុញ្ញាតឱ្យអ្នកបង្កើតការបង្ហាញរូបភាព (visualizations) នៅខាងក្រៅ editor។
