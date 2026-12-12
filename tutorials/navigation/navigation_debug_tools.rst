.. _doc_navigation_debug_tools:

ឧបករណ៍ Debug សម្រាប់ការរុករក
============================

.. note::

    ឧបករណ៍ debug, លក្ខណៈសម្បត្តិ និងអនុគមន៍ទាំងនេះអាចប្រើបានតែនៅក្នុង Godot debug builds ប៉ុណ្ណោះ។
    កុំប្រើពួកវានៅក្នុងកូដដែលនឹងក្លាយជាផ្នែកនៃ release build។

ការបើកដំណើរការ Navigation Debug
--------------------------------

ការបង្ហាញរូបភាព navigation debug ត្រូវបានបើកតាមលំនាំដើមនៅខាងក្នុង editor។
ដើម្បីមើលឃើញ navigation mesh និងការតភ្ជាប់នៅពេលដំណើរការ (runtime) ផងដែរ សូមបើកជម្រើស **Visible Navigation** នៅក្នុងម៉ឺនុយ **Debug** របស់ editor។

.. image:: img/navigation_debug_toggle.png

នៅក្នុង Godot debug builds navigation debug ក៏អាចត្រូវបានបើក ឬបិទតាមរយៈ NavigationServer singletons ពីស្គ្រីបផងដែរ។

.. tabs::
 .. code-tab:: gdscript GDScript

    NavigationServer2D.set_debug_enabled(false)
    NavigationServer3D.set_debug_enabled(true)

 .. code-tab:: csharp

    NavigationServer2D.SetDebugEnabled(false);
    NavigationServer3D.SetDebugEnabled(true);

ការបង្ហាញរូបភាព debug បច្ចុប្បន្នគឺផ្អែកលើ Nodes នៅក្នុង SceneTree។ ប្រសិនបើ :ref:`NavigationServer2D<class_NavigationServer2D>` ឬ :ref:`NavigationServer3D<class_NavigationServer3D>`
APIs ត្រូវបានប្រើប្រាស់ទាំងស្រុង នោះការផ្លាស់ប្តូរនឹងមិនត្រូវបានឆ្លុះបញ្ចាំងដោយឧបករណ៍ debug navigation ទេ។

ការកំណត់ Navigation Debug
-------------------------

រូបរាងរបស់ navigation debug អាចត្រូវបានផ្លាស់ប្តូរនៅក្នុង ProjectSettings ក្រោម ``debug/shapes/navigation``។
លក្ខណៈពិសេស debug មួយចំនួនក៏អាចត្រូវបានបើក ឬបិទតាមចិត្តផងដែរ ប៉ុន្តែអាចតម្រូវឱ្យចាប់ផ្តើមឈុតឆាក (scene) ឡើងវិញដើម្បីឱ្យមានប្រសិទ្ធភាព។

.. image:: img/nav_debug_settings.png

ការ Debug ពហុកោណ Navigation Mesh
----------------------------------

ប្រសិនបើ ``enable_edge_lines`` ត្រូវបានបើក គែមនៃពហុកោណ navigation mesh នឹងត្រូវបានបន្លិច។
ប្រសិនបើ ``enable_edge_lines_xray`` ត្រូវបានបើកផងដែរ គែមនៃ navigation mesh នឹងអាចមើលឃើញឆ្លងកាត់ធរណីមាត្រ (geometry)។

ប្រសិនបើ ``enable_geometry_face_random_color`` ត្រូវបានបើក ពណ៌នៃផ្ទៃ navigation mesh នីមួយៗនឹងត្រូវបានលាយជាមួយនឹងពណ៌ចៃដន្យ ដែលពណ៌នោះត្រូវបានលាយជាមួយនឹងពណ៌ដែលបានបញ្ជាក់នៅក្នុង ``geometry_face_color``។

.. image:: img/nav_debug_xray_edge_lines.png

ការ Debug ការតភ្ជាប់គែម
-----------------------

នៅពេលដែល navigation mesh ពីរត្រូវបានភ្ជាប់នៅក្នុងចម្ងាយ ``edge_connection_margin`` ការតភ្ជាប់នឹងត្រូវបានបង្ហាញជាន់ពីលើ។
ពណ៌នៃការបង្ហាញជាន់ពីលើត្រូវបានគ្រប់គ្រងដោយ ``edge_connection_color``។
ការតភ្ជាប់អាចត្រូវបានធ្វើឱ្យមើលឃើញឆ្លងកាត់ធរណីមាត្រជាមួយ ``enable_edge_connections_xray``។

.. image:: img/nav_edge_connection2d.gif

.. image:: img/nav_edge_connection3d.gif

.. note::

    ការតភ្ជាប់គែមអាចមើលឃើញតែនៅពេលដែល NavigationServer កំពុងដំណើរការប៉ុណ្ណោះ។

ការ Debug ដំណើរការ
------------------

ដើម្បីវាស់ស្ទង់ដំណើរការរបស់ NavigationServer មានឧបករណ៍ត្រួតពិនិត្យពិសេសមួយដែលអាចរកបាននៅក្នុង Editor Debugger ក្រោម *Debugger->Monitors->Navigation Process*។

.. image:: img/navigation_debug_performance1.webp

Navigation Process បង្ហាញពីរយៈពេលដែល NavigationServer ចំណាយក្នុងការធ្វើបច្ចុប្បន្នភាពផ្នែកខាងក្នុងរបស់វានៅក្នុង update frame នេះគិតជាមិល្លីវិនាទី។
Navigation Process ដំណើរការស្រដៀងនឹង Process សម្រាប់ការបង្ហាញ visual frame និង Physics Process សម្រាប់ការប៉ះទង្គិច និងការធ្វើបច្ចុប្បន្នភាពថេរ។

Navigation Process គិតបញ្ចូលការធ្វើបច្ចុប្បន្នភាពទាំងអស់ទៅលើ **navigation maps**, **navigation regions** និង **navigation agents** ក៏ដូចជា **ការគណនាការគេចវេះ (avoidance calculations)** ទាំងអស់សម្រាប់ update frame។

.. note::

    Navigation Process មិនរាប់បញ្ចូលដំណើរការរកផ្លូវ (pathfinding performance) ទេ ព្រោះការរកផ្លូវដំណើរការលើទិន្នន័យផែនទីរុករកដោយឯករាជ្យពីការធ្វើបច្ចុប្បន្នភាពរបស់ server process។

ជាទូទៅ Navigation Process គួរតែត្រូវបានរក្សាឱ្យទាប និងមានស្ថេរភាពតាមដែលអាចធ្វើទៅបានសម្រាប់ដំណើរការ runtime ដើម្បីជៀសវាងបញ្ហា frame rate។
សូមចំណាំថាដោយសារការធ្វើបច្ចុប្បន្នភាព NavigationServer process កើតឡើងនៅពាក់កណ្តាលនៃការធ្វើបច្ចុប្បន្នភាពរូបវិទ្យា ការកើនឡើងនៃ Navigation Process នឹងបង្កើន Physics Process ដោយស្វ័យប្រវត្តិក្នុងបរិមាណដូចគ្នា។

ការរុករកក៏ផ្តល់នូវស្ថិតិលម្អិតបន្ថែមទៀតអំពីវត្ថុដែលទាក់ទងនឹងការរុករកបច្ចុប្បន្ន និងសមាសភាពផែនទីរុករកនៅលើ NavigationServer ផងដែរ។

.. image:: img/navigation_debug_performance2.webp

ស្ថិតិរុករកដែលបង្ហាញនៅទីនេះមិនអាចត្រូវបានវិនិច្ឆ័យថាល្អ ឬអាក្រក់សម្រាប់ដំណើរការនោះទេ ព្រោះវាអាស្រ័យទាំងស្រុងលើគម្រោងថាតើអ្វីដែលអាចចាត់ទុកថាសមហេតុផល ឬហួសហេតុពេក។

ស្ថិតិរុករកជួយកំណត់អត្តសញ្ញាណការកកស្ទះដំណើរការ (performance bottlenecks) ដែលមិនសូវច្បាស់លាស់ ព្រោះប្រភពនៃបញ្ហាប្រហែលជាមិនតែងតែមានការបង្ហាញដែលអាចមើលឃើញនោះទេ។
ឧទាហរណ៍ បញ្ហាដំណើរការរកផ្លូវដែលបង្កើតឡើងដោយ navigation mesh ដែលលម្អិតពេកជាមួយនឹងគែម / ពហុកោណរាប់ពាន់ ឬបញ្ហាដែលបង្កឡើងដោយ procedural navigation ដែលដំណើរការខុស។
