.. _doc_spring_arm:

កាមេរ៉ាមនុស្សទីបីជាមួយ Spring Arm
==================================

សេចក្តីផ្តើម
------------

ហ្គេម 3D ជាញឹកញាប់មានកាមេរ៉ាមនុស្សទីបី (third-person camera) ដែលតាមដាន និង
បង្វិលជុំវិញអ្វីមួយ ដូចជាតួអង្គអ្នកលេង ឬយានយន្ត។

នៅក្នុង Godot នេះអាចធ្វើបានដោយកំណត់ :ref:`Camera3D <class_Camera3D>` ជាណូដកូន (child) របស់ណូដមួយ។
ទោះជាយ៉ាងណា ប្រសិនបើអ្នកសាកល្បងវិធីនេះដោយគ្មានជំហានបន្ថែម អ្នកនឹងសម្គាល់ឃើញថាកាមេរ៉ាជ្រៀតចូលទៅក្នុងធរណីមាត្រ (geometry) ហើយបាំងឈុតឆាក។

នេះជាកន្លែងដែលណូដ :ref:`SpringArm3D <class_SpringArm3D>` ចូលមកជួយដោះស្រាយ។

តើ Spring Arm គឺជាអ្វី?
-----------------------

Spring arm មានសមាសធាតុសំខាន់ពីរដែលប៉ះពាល់ដល់ឥរិយាបថរបស់វា។

"ប្រវែង" (length) របស់ spring arm គឺជាចម្ងាយពីទីតាំងសកល (global position) របស់វាដើម្បីពិនិត្យមើលការប៉ះទង្គិច (collisions)៖

.. image:: img/spring_arm_position_length.webp

"រូបរាង" (shape) របស់ spring arm គឺជាអ្វីដែលវាប្រើដើម្បីពិនិត្យមើលការប៉ះទង្គិច។ Spring arm នឹង "អូសកាត់" (sweep) រូបរាងនេះពីចំណុចដើមរបស់វាចេញទៅកាន់ប្រវែងរបស់វា។

.. image:: img/spring_arm_shape.webp

Spring arm ព្យាយាមរក្សាណូដកូនទាំងអស់របស់វានៅចុងម្ខាងទៀតនៃប្រវែងរបស់វា។ នៅពេលដែលរូបរាងប៉ះទង្គិចនឹងអ្វីមួយ ណូដកូនទាំងនោះត្រូវបានដាក់នៅត្រង់ ឬជិតចំណុចប៉ះទង្គិចនោះជំនួសវិញ៖

.. image:: img/spring_arm_children.webp

Spring arm ជាមួយកាមេរ៉ា
------------------------

នៅពេលដែលកាមេរ៉ាត្រូវបានដាក់ជាណូដកូនរបស់ spring arm រូបរាងពីរ៉ាមីតដែលតំណាងឱ្យកាមេរ៉ានឹងត្រូវបានប្រើជារូបរាងសម្រាប់ពិនិត្យការប៉ះទង្គិច។

ពីរ៉ាមីតនេះតំណាងឱ្យ **ផ្ទៃជិត (near plane)** របស់កាមេរ៉ា៖

.. image:: img/spring_arm_camera_shape.webp

.. note:: ប្រសិនបើ spring arm ត្រូវបានផ្តល់រូបរាងជាក់លាក់មួយ នោះរូបរាងនោះនឹងត្រូវបានប្រើ **ជានិច្ច**។

    រូបរាងរបស់កាមេរ៉ាត្រូវបានប្រើតែនៅពេលដែលកាមេរ៉ាជា **ណូដកូនផ្ទាល់ (direct child)** របស់ spring arm ប៉ុណ្ណោះ។

    ប្រសិនបើគ្មានរូបរាងណាមួយត្រូវបានផ្តល់ឱ្យ ហើយកាមេរ៉ាមិនមែនជាណូដកូនផ្ទាល់ទេ នោះ spring arm នឹងប្តូរទៅប្រើ ray cast ជំនួសវិញ ដែលមិនត្រឹមត្រូវសម្រាប់ការប៉ះទង្គិចរបស់កាមេរ៉ា និងមិនត្រូវបានណែនាំឡើយ។

រៀងរាល់ស៊ុមដំណើរការរូបវិទ្យា (physics process frame) spring arm នឹងធ្វើ motion cast ដើម្បីពិនិត្យមើលថាតើមានការប៉ះទង្គិចនឹងអ្វីមួយឬអត់៖

.. image:: img/spring_arm_camera_motion_cast.webp

នៅពេលដែលរូបរាងប៉ះនឹងអ្វីមួយ កាមេរ៉ានឹងត្រូវបានដាក់នៅត្រង់ ឬជិតចំណុចប៉ះទង្គិចនោះ៖

.. image:: img/spring_arm_camera_collision.webp

ការដំឡើង Spring Arm និងកាមេរ៉ា
-------------------------------

តោះបន្ថែមការដំឡើងកាមេរ៉ា spring arm ទៅក្នុងគម្រោងសាកល្បង platformer។

.. note:: អ្នកអាចទាញយកគម្រោងសាកល្បង Platformer 3D នៅលើ `GitHub <https://github.com/godotengine/godot-demo-projects/tree/master/3d/platformer>`_ ឬប្រើ `Asset Library <https://godotengine.org/asset-library/asset/2748>`_។

ជាទូទៅ សម្រាប់ការដំឡើងកាមេរ៉ាមនុស្សទីបី អ្នកនឹងមានណូដចំនួនបីជាណូដកូនរបស់ណូដដែលអ្នកកំពុងតាមដាន៖

- ``Node3D`` ("ចំណុចបង្វិល (pivot point)" សម្រាប់កាមេរ៉ា)

    - ``SpringArm3D``

        - ``Camera3D``

បើកឈុត ``player/player.tscn``។ ដំឡើងណូដទាំងនេះជាណូដកូនរបស់តួអង្គអ្នកលេង ហើយផ្តល់ឈ្មោះតែមួយគត់ (unique names) ឱ្យពួកវា ដើម្បីឱ្យយើងអាចស្វែងរកពួកវានៅក្នុងស្គ្រីបរបស់យើងបាន។ **សូមប្រាកដថាអ្នកបានលុបណូដកាមេរ៉ាដែលមានស្រាប់ចោល!**

.. image:: img/spring_arm_editor_setup.webp

តោះរំកិលចំណុចបង្វិលឡើងលើ ``2`` នៅលើអ័ក្ស Y ដើម្បីកុំឱ្យវានៅលើដី៖

.. image:: img/spring_arm_pivot_setup.webp


ផ្តល់ប្រវែង ``3`` ដល់ spring arm ដើម្បីឱ្យវានៅពីក្រោយតួអង្គ៖

.. image:: img/spring_arm_length_setup.webp

.. note:: ទុក **Shape** របស់ spring arm ជា ``<empty>``។ តាមវិធីនេះ វានឹងប្រើរូបរាងពីរ៉ាមីតរបស់កាមេរ៉ា។

    ប្រសិនបើអ្នកចង់ អ្នកក៏អាចសាកល្បងរូបរាងផ្សេងទៀតបានដែរ - ស្វ៊ែរ (sphere) គឺជាជម្រើសទូទៅមួយ ព្រោះវារអិលបានរលូនតាមគែម។

ធ្វើបច្ចុប្បន្នភាពផ្នែកខាងលើនៃ ``player/player.gd`` ដើម្បីទាញយកកាមេរ៉ា និងចំណុចបង្វិលតាមឈ្មោះតែមួយគត់របស់ពួកវា៖

.. code-block:: gdscript
    :caption: player/player.gd

    # Comment out this existing camera line.
    # @onready var _camera := $Target/Camera3D as Camera3D

    @onready var _camera := %Camera3D as Camera3D
    @onready var _camera_pivot := %CameraPivot as Node3D

បន្ថែមអនុគមន៍ ``_unhandled_input`` ដើម្បីពិនិត្យមើលចលនាកាមេរ៉ា រួចបង្វិលចំណុចបង្វិលទៅតាមនោះ៖

.. code-block:: gdscript
    :caption: player/player.gd

    @export_range(0.0, 1.0) var mouse_sensitivity = 0.01
    @export var tilt_limit = deg_to_rad(75)


    func _unhandled_input(event: InputEvent) -> void:
        # Mouselook implemented using `screen_relative` for resolution-independent sensitivity.
        if event is InputEventMouseMotion:
            _camera_pivot.rotation.x -= event.screen_relative.y * mouse_sensitivity
            # Prevent the camera from rotating too far up or down.
            _camera_pivot.rotation.x = clampf(_camera_pivot.rotation.x, -tilt_limit, tilt_limit)
            _camera_pivot.rotation.y += -event.screen_relative.x * mouse_sensitivity

ដោយការបង្វិលចំណុចបង្វិល spring arm ក៏នឹងត្រូវបានបង្វិលផងដែរ ហើយវានឹងផ្លាស់ប្តូរទីតាំងរបស់កាមេរ៉ា។
ដំណើរការហ្គេម ហើយសម្គាល់ឃើញថាចលនាកណ្ដុរ (mouse) ឥឡូវនេះបង្វិលកាមេរ៉ាជុំវិញតួអង្គ។ ប្រសិនបើកាមេរ៉ារំកិលចូលទៅក្នុងជញ្ជាំង វានឹងប៉ះទង្គិចជាមួយជញ្ជាំងនោះ។

.. video:: video/spring_arm_camera.webm
   :alt: កាមេរ៉ាដែលភ្ជាប់ទៅនឹង spring arm កំពុងប៉ះទង្គិចជាមួយជញ្ជាំង
   :autoplay:
   :loop:
   :muted:
   :align: default
