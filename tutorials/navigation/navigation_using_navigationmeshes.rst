.. _doc_navigation_using_navigationmeshes:

ការប្រើប្រាស់ Navigation Meshes
================================

.. image:: img/nav_meshes.webp

កំណែ 2D និង 3D នៃ navigation mesh អាចរកបានជា
:ref:`NavigationPolygon<class_NavigationPolygon>` និង
:ref:`NavigationMesh<class_NavigationMesh>` រៀងៗខ្លួន។

.. note::

    Navigation mesh គ្រាន់តែពិពណ៌នាអំពីតំបន់ដែលអាចឆ្លងកាត់បានសម្រាប់ទីតាំងកណ្តាលរបស់ភ្នាក់ងារប៉ុណ្ណោះ។ តម្លៃកាំ (radius) ណាមួយដែលភ្នាក់ងារអាចមានត្រូវបានមិនអើពើ។
    ប្រសិនបើអ្នកចង់ឱ្យការរកផ្លូវគិតគូរពីទំហំ (ការប៉ះទង្គិច) របស់ភ្នាក់ងារ អ្នកត្រូវបង្រួម navigation mesh ឱ្យសមស្រប។

ការរុករកដំណើរការដោយឯករាជ្យពីផ្នែកផ្សេងទៀតនៃម៉ាស៊ីនហ្គេម (engine) ដូចជាការបង្ហាញរូបភាព (rendering) ឬរូបវិទ្យា (physics)។
Navigation meshes គឺជារបស់តែមួយគត់ដែលត្រូវបានពិចារណានៅពេលធ្វើការរកផ្លូវ ឧទាហរណ៍ រូបភាព និងរូបរាងប៉ះទង្គិចត្រូវបានមិនអើពើទាំងស្រុងដោយប្រព័ន្ធរុករក។
ប្រសិនបើអ្នកត្រូវការគិតគូរទិន្នន័យផ្សេងទៀត (ដូចជារូបភាពជាដើម) នៅពេលធ្វើការរកផ្លូវ អ្នកត្រូវកែសម្រួល navigation meshes របស់អ្នកឱ្យសមស្រប។
ដំណើរការនៃការបញ្ចូលការរឹតបន្តឹងការរុករកទៅក្នុង navigation meshes ត្រូវបានគេហៅជាទូទៅថា navigation mesh baking។

.. figure:: img/nav_mesh_vs_physics.webp
   :align: center
   :alt: ការប្រៀបធៀប navigation mesh polygon convex ទល់នឹង concave

   Navigation mesh ពិពណ៌នាអំពីផ្ទៃដែលភ្នាក់ងារអាចឈរដោយសុវត្ថិភាពជាមួយចំណុចកណ្តាលរបស់វា បើប្រៀបធៀបទៅនឹងរូបរាងរូបវិទ្យាដែលពិពណ៌នាអំពីព្រំដែនប៉ះទង្គិចខាងក្រៅ។

ប្រសិនបើអ្នកជួបប្រទះបញ្ហាការជ្រៀតចូល (clipping) ឬការប៉ះទង្គិចខណៈពេលកំពុងដើរតាមផ្លូវរុករក សូមចងចាំជានិច្ចថាអ្នកត្រូវប្រាប់ប្រព័ន្ធរុករកអំពីបំណងរបស់អ្នកតាមរយៈ navigation mesh ដែលសមស្រប។
ដោយខ្លួនវាផ្ទាល់ ប្រព័ន្ធរុករកនឹងមិនដឹងថា "នេះគឺជាដើមឈើ / ថ្ម / ជញ្ជាំង collision shape ឬ visual mesh" នោះទេ ព្រោះវាដឹងតែថា "នៅទីនេះខ្ញុំត្រូវបានប្រាប់ថាខ្ញុំអាចរកផ្លូវដោយសុវត្ថិភាព ព្រោះវានៅលើ navigation mesh"។

.. _doc_navigation_navmesh_baking:

ការ Bake Navigation Mesh អាចត្រូវបានធ្វើឡើងដោយប្រើ :ref:`NavigationRegion2D<class_NavigationRegion2D>` ឬ :ref:`NavigationRegion3D<class_NavigationRegion3D>` ឬដោយប្រើ
:ref:`NavigationServer2D<class_NavigationServer2D>` និង :ref:`NavigationServer3D<class_NavigationServer3D>` API ដោយផ្ទាល់។

.. _doc_navigation_using_navigationmeshes_baking_navigation_mesh_with_navigationregion:

ការ Bake Navigation Mesh ជាមួយ NavigationRegion
------------------------------------------------

.. figure:: img/nav_mesh_baking_steps.gif
   :align: center
   :alt: ជំហាននៃការ bake navigation mesh

   ការ bake navigation mesh ជាមួយ agent radius offset ពីធរណីមាត្រ។

ការ bake navigation mesh ត្រូវបានធ្វើឱ្យងាយស្រួលប្រើប្រាស់ជាងមុនជាមួយ node NavigationRegion។ នៅពេល bake ជាមួយ NavigationRegion
node ជំហានវិភាគ (parsing) ការ bake និងការធ្វើបច្ចុប្បន្នភាពតំបន់នីមួយៗត្រូវបានបញ្ចូលគ្នាទៅក្នុងអនុគមន៍តែមួយ។

Nodes ទាំងនេះអាចរកបានក្នុង 2D និង 3D ជា :ref:`NavigationRegion2D<class_NavigationRegion2D>` និង :ref:`NavigationRegion3D<class_NavigationRegion3D>` រៀងៗខ្លួន។

.. tip::

    ``source_geometry_mode`` របស់ navigation mesh អាចត្រូវបានប្តូរទៅវិភាគឈ្មោះក្រុម node ជាក់លាក់ ដូច្នេះ nodes ដែលគួរត្រូវបាន bake អាចត្រូវបានដាក់នៅកន្លែងណាក៏បានក្នុងឈុតឆាក។

.. tabs::

   .. tab:: ការ Bake ជាមួយ NavigationRegion2D

        នៅពេលដែល node NavigationRegion2D ត្រូវបានជ្រើសរើសនៅក្នុង Editor ជម្រើស bake ក៏ដូចជាឧបករណ៍គូរពហុកោណនឹងលេចឡើងនៅក្នុងរបារខាងលើនៃ Editor។

        .. image:: img/nav_region_baking_01.webp

        ដើម្បីឱ្យតំបន់ដំណើរការ ធនធាន :ref:`NavigationPolygon<class_NavigationPolygon>` ត្រូវតែបន្ថែម។

        បន្ទាប់មក លក្ខណៈសម្បត្តិដើម្បីវិភាគ និង bake navigation mesh គឺជាផ្នែកមួយនៃធនធានដែលបានប្រើ ហើយអាចរកបាននៅក្នុង resource Inspector។

        .. image:: img/nav_region_baking_02.webp

        លទ្ធផលនៃការវិភាគធរណីមាត្រប្រភពអាចត្រូវបានជះឥទ្ធិពលដោយលក្ខណៈសម្បត្តិដូចខាងក្រោម។

        - ``parsed_geometry_type`` ដែលត្រងថាតើវត្ថុមើលឃើញ (visual objects) ឬវត្ថុរូបវិទ្យា (physics objects) ឬទាំងពីរគួរតែត្រូវបានវិភាគពី :ref:`SceneTree<class_SceneTree>`។
          សម្រាប់ព័ត៌មានលម្អិតបន្ថែមអំពីវត្ថុអ្វីខ្លះដែលត្រូវបានវិភាគ និងរបៀបធ្វើ សូមមើលផ្នែកអំពីការវិភាគធរណីមាត្រប្រភពខាងក្រោម។
        - ``collision_mask`` ត្រងថាតើវត្ថុប៉ះទង្គិចរូបវិទ្យាណាខ្លះដែលត្រូវបានរាប់បញ្ចូល នៅពេលដែល ``parsed_geometry_type`` រួមបញ្ចូល static colliders។
        - ``source_geometry_mode`` ដែលកំណត់ថាតើត្រូវចាប់ផ្តើមការវិភាគលើ node ណាខ្លះ និងរបៀបឆ្លងកាត់ :ref:`SceneTree<class_SceneTree>`។
        - ``source_geometry_group_name`` ត្រូវបានប្រើនៅពេលដែលមានតែក្រុម node ជាក់លាក់មួយប៉ុណ្ណោះដែលគួរត្រូវបានវិភាគ។ អាស្រ័យលើ ``source_geometry_mode`` ដែលបានជ្រើសរើស។

        ជាមួយនឹងធរណីមាត្រប្រភពដែលបានបន្ថែម លទ្ធផលនៃការ baking អាចត្រូវបានគ្រប់គ្រងដោយលក្ខណៈសម្បត្តិដូចខាងក្រោម។

        - ``cell_size`` កំណត់ទំហំ rasterization grid ហើយគួរតែត្រូវគ្នានឹងទំហំផែនទីរុករក។
        - ``agent_radius`` បង្រួម navigation mesh ដែលបាន bake ដើម្បីឱ្យមានចន្លោះគ្រប់គ្រាន់សម្រាប់ទំហំ (ការប៉ះទង្គិច) របស់ភ្នាក់ងារ។

        ការ bake របស់ NavigationRegion2D ក៏អាចត្រូវបានប្រើនៅពេលដំណើរការជាមួយស្គ្រីបផងដែរ។

        .. tabs::
         .. code-tab:: gdscript GDScript

            var on_thread: bool = true
            bake_navigation_polygon(on_thread)

         .. code-tab:: csharp

            bool onThread = true;
            BakeNavigationPolygon(onThread);

        ដើម្បីសាកល្បងការ bake 2D យ៉ាងរហ័សជាមួយការកំណត់លំនាំដើម៖

        - បន្ថែម :ref:`NavigationRegion2D<class_NavigationRegion2D>`។
        - បន្ថែមធនធាន :ref:`NavigationPolygon<class_NavigationPolygon>` ទៅ NavigationRegion2D។
        - បន្ថែម :ref:`Polygon2D<class_Polygon2D>` នៅខាងក្រោម NavigationRegion2D។
        - គូរគ្រោង NavigationPolygon ១ ជាមួយឧបករណ៍គូរ NavigationRegion2D ដែលបានជ្រើសរើស។
        - គូរគ្រោង Polygon2D ១ នៅខាងក្នុងគ្រោង NavigationPolygon ជាមួយឧបករណ៍គូរ Polygon2D ដែលបានជ្រើសរើស។
        - ចុចប៊ូតុង Editor bake ហើយ navigation mesh គួរតែលេចឡើង។

        .. image:: img/nav_region_baking_01.webp

        .. image:: img/nav_mesh_mini_2d.webp

   .. tab:: ការ Bake ជាមួយ NavigationRegion3D

        នៅពេលដែល node NavigationRegion3D ត្រូវបានជ្រើសរើសនៅក្នុង Editor ជម្រើស bake នឹងលេចឡើងនៅក្នុងរបារខាងលើនៃ Editor។

        .. image:: img/nav_mesh_bake_toolbar.webp

        ដើម្បីឱ្យតំបន់ដំណើរការ ធនធាន :ref:`NavigationMesh<class_NavigationMesh>` ត្រូវតែបន្ថែម។

        បន្ទាប់មក លក្ខណៈសម្បត្តិដើម្បីវិភាគ និង bake navigation mesh គឺជាផ្នែកមួយនៃធនធានដែលបានប្រើ ហើយអាចរកបាននៅក្នុង resource Inspector។

        .. image:: img/nav_region3d_baking_01.webp

        លទ្ធផលនៃការវិភាគធរណីមាត្រប្រភពអាចត្រូវបានជះឥទ្ធិពលដោយលក្ខណៈសម្បត្តិដូចខាងក្រោម។

        - ``parsed_geometry_type`` ដែលត្រងថាតើវត្ថុមើលឃើញ ឬវត្ថុរូបវិទ្យា ឬទាំងពីរគួរតែត្រូវបានវិភាគពី :ref:`SceneTree<class_SceneTree>`។
          សម្រាប់ព័ត៌មានលម្អិតបន្ថែមអំពីវត្ថុអ្វីខ្លះដែលត្រូវបានវិភាគ និងរបៀបធ្វើ សូមមើលផ្នែកអំពីការវិភាគធរណីមាត្រប្រភពខាងក្រោម។
        - ``collision_mask`` ត្រងថាតើវត្ថុប៉ះទង្គិចរូបវិទ្យាណាខ្លះដែលត្រូវបានរាប់បញ្ចូល នៅពេលដែល ``parsed_geometry_type`` រួមបញ្ចូល static colliders។
        - ``source_geometry_mode`` ដែលកំណត់ថាតើត្រូវចាប់ផ្តើមការវិភាគលើ node ណាខ្លះ និងរបៀបឆ្លងកាត់ :ref:`SceneTree<class_SceneTree>`។
        - ``source_geometry_group_name`` ត្រូវបានប្រើនៅពេលដែលមានតែក្រុម node ជាក់លាក់មួយប៉ុណ្ណោះដែលគួរត្រូវបានវិភាគ។ អាស្រ័យលើ ``source_geometry_mode`` ដែលបានជ្រើសរើស។

        ជាមួយនឹងធរណីមាត្រប្រភពដែលបានបន្ថែម លទ្ធផលនៃការ baking អាចត្រូវបានគ្រប់គ្រងដោយលក្ខណៈសម្បត្តិដូចខាងក្រោម។

        - ``cell_size`` និង ``cell_height`` កំណត់ទំហំ rasterization voxel grid ហើយគួរតែត្រូវគ្នានឹងទំហំផែនទីរុករក។
        - ``agent_radius`` បង្រួម navigation mesh ដែលបាន bake ដើម្បីឱ្យមានចន្លោះគ្រប់គ្រាន់សម្រាប់ទំហំ (ការប៉ះទង្គិច) របស់ភ្នាក់ងារ។
        - ``agent_height`` ដកចេញនូវតំបន់ពី navigation mesh ដែលភ្នាក់ងារខ្ពស់ពេកមិនអាចចូលបាន។
        - ``agent_max_climb`` និង ``agent_max_slope`` ដកចេញនូវតំបន់ដែលភាពខុសគ្នានៃកម្ពស់រវាង voxels ជិតខាងធំពេក ឬកន្លែងដែលផ្ទៃរបស់វាចោតពេក។

        .. warning::

            ``cell_size`` ឬ ``cell_height`` ដែលតូចពេកអាចបង្កើត voxels ច្រើនខ្លាំងណាស់ រហូតដល់វាមានសក្តានុពលធ្វើឱ្យហ្គេមគាំង ឬបិទតែម្តង។


        ការ bake របស់ NavigationRegion3D ក៏អាចត្រូវបានប្រើនៅពេលដំណើរការជាមួយស្គ្រីបផងដែរ។

        .. tabs::
         .. code-tab:: gdscript GDScript

            var on_thread: bool = true
            bake_navigation_mesh(on_thread)

         .. code-tab:: csharp

            bool onThread = true;
            BakeNavigationMesh(onThread);

        ដើម្បីសាកល្បងការ bake 3D យ៉ាងរហ័សជាមួយការកំណត់លំនាំដើម៖

        - បន្ថែម :ref:`NavigationRegion3D<class_NavigationRegion3D>`។
        - បន្ថែមធនធាន :ref:`NavigationMesh<class_NavigationMesh>` ទៅ NavigationRegion3D។
        - បន្ថែម :ref:`MeshInstance3D<class_MeshInstance3D>` នៅខាងក្រោម NavigationRegion3D។
        - បន្ថែម :ref:`PlaneMesh<class_PlaneMesh>` ទៅ MeshInstance3D។
        - ចុចប៊ូតុង Editor bake ហើយ navigation mesh គួរតែលេចឡើង។

        .. image:: img/nav_mesh_bake_toolbar.webp

        .. image:: img/nav_mesh_mini_3d.webp

.. _doc_navigation_using_navigationmeshes_baking_navigation_mesh_with_navigationserver:

ការ Bake Navigation Mesh ជាមួយ NavigationServer
--------------------------------------------------

:ref:`NavigationServer2D<class_NavigationServer2D>` និង :ref:`NavigationServer3D<class_NavigationServer3D>` មានអនុគមន៍ API ដើម្បីហៅជំហាននីមួយៗនៃដំណើរការ baking navigation mesh ដោយឡែកពីគ្នា។

- ``parse_source_geometry_data()`` អាចត្រូវបានប្រើដើម្បីវិភាគធរណីមាត្រប្រភពទៅជាធនធានដែលអាចប្រើឡើងវិញ និងអាច serialize បាន។
- ``bake_from_source_geometry_data()`` អាចត្រូវបានប្រើដើម្បី bake navigation mesh ពីទិន្នន័យដែលបានវិភាគរួចហើយ ឧទាហរណ៍ ដើម្បីជៀសវាងបញ្ហាដំណើរការ runtime ជាមួយការវិភាគ (ដែលមិនចាំបាច់)។
- ``bake_from_source_geometry_data_async()`` គឺដូចគ្នា ប៉ុន្តែ bake navigation mesh ដោយពន្យារពេលជាមួយ threads ដោយមិនរារាំង main thread។

បើប្រៀបធៀបទៅនឹង NavigationRegion នោះ NavigationServer ផ្តល់នូវការគ្រប់គ្រងលម្អិតជាងមុនលើដំណើរការ baking navigation mesh។
ម្យ៉ាងវិញទៀត វាស្មុគស្មាញជាងក្នុងការប្រើ ប៉ុន្តែក៏ផ្តល់ជម្រើសកម្រិតខ្ពស់បន្ថែមទៀតផងដែរ។

អត្ថប្រយោជន៍ផ្សេងទៀតរបស់ NavigationServer លើ NavigationRegion គឺ៖

- Server អាចវិភាគធរណីមាត្រប្រភពដោយមិនចាំបាច់ bake ឧទាហរណ៍ ដើម្បីរក្សាទុកក្នុង cache សម្រាប់ប្រើប្រាស់ពេលក្រោយ។
- Server អនុញ្ញាតឱ្យជ្រើសរើស root node ដែលត្រូវចាប់ផ្តើមការវិភាគធរណីមាត្រប្រភពដោយដៃ។
- Server អាចទទួលយក និង bake ពីទិន្នន័យធរណីមាត្រប្រភពដែលបានបង្កើតតាមនីតិវិធី។
- Server អាច bake navigation meshes ច្រើនជាបន្តបន្ទាប់ ខណៈពេលដែលប្រើ (ឡើងវិញ) ទិន្នន័យធរណីមាត្រប្រភពដូចគ្នា។

ដើម្បី bake navigation meshes ជាមួយ NavigationServer ធរណីមាត្រប្រភពត្រូវបានទាមទារ។
ធរណីមាត្រប្រភពគឺជាទិន្នន័យធរណីមាត្រដែលគួរតែត្រូវបានពិចារណានៅក្នុងដំណើរការ baking navigation mesh។
ទាំង navigation meshes សម្រាប់ 2D និង 3D ត្រូវបានបង្កើតដោយការ bake ពួកវាពីធរណីមាត្រប្រភព។

កំណែ 2D និង 3D នៃធនធានធរណីមាត្រប្រភពអាចរកបានជា
:ref:`NavigationMeshSourceGeometryData2D<class_NavigationMeshSourceGeometryData2D>` និង
:ref:`NavigationMeshSourceGeometryData3D<class_NavigationMeshSourceGeometryData3D>` រៀងៗខ្លួន។

ធរណីមាត្រប្រភពអាចជាធរណីមាត្រដែលបានវិភាគពី visual meshes ពី physics collision
ឬអារេទិន្នន័យដែលបានបង្កើតតាមនីតិវិធី ដូចជាគ្រោង (2D) និងផ្ទៃត្រីកោណ (3D)។
ដើម្បីភាពងាយស្រួល ធរណីមាត្រប្រភពត្រូវបានវិភាគជាទូទៅដោយផ្ទាល់ពីការរៀបចំ node នៅក្នុង SceneTree។
សម្រាប់ការ (re)bake navigation mesh នៅពេលដំណើរការ សូមដឹងថាការវិភាគធរណីមាត្រតែងតែកើតឡើងនៅលើ main thread។

.. note::

    SceneTree មិនមែនជា thread-safe ទេ។ ការវិភាគធរណីមាត្រប្រភពពី SceneTree អាចធ្វើបានតែនៅលើ main thread ប៉ុណ្ណោះ។

.. warning::

    ទិន្នន័យពី visual meshes និងពហុកោណត្រូវទទួលបានពី GPU ដែលធ្វើឱ្យ RenderingServer រអាក់រអួលក្នុងដំណើរការ។
    សម្រាប់ការ (re)baking នៅពេលដំណើរការ គួរប្រើរូបរាងរូបវិទ្យាជាធរណីមាត្រប្រភពដែលបានវិភាគ។

ធរណីមាត្រប្រភពត្រូវបានរក្សាទុកនៅខាងក្នុងធនធាន ដូច្នេះធរណីមាត្រដែលបានបង្កើតអាចត្រូវបានប្រើឡើងវិញសម្រាប់ការ bake ច្រើនដង។
ឧទាហរណ៍ ការ bake navigation meshes ច្រើនសម្រាប់ទំហំភ្នាក់ងារផ្សេងៗគ្នាពីធរណីមាត្រប្រភពដូចគ្នា។
នេះក៏អនុញ្ញាតឱ្យរក្សាទុកធរណីមាត្រប្រភពទៅថាស (disk) ដើម្បីអាចផ្ទុកវានៅពេលក្រោយ ឧទាហរណ៍ ដើម្បីជៀសវាងបន្ទុកនៃការវិភាគវាម្តងទៀតនៅពេលដំណើរការ។

ជាទូទៅ ទិន្នន័យធរណីមាត្រគួរតែត្រូវបានរក្សាឱ្យសាមញ្ញបំផុត។ គែមឱ្យបានច្រើនតាមដែលត្រូវការ ប៉ុន្តែតិចបំផុតតាមដែលអាចធ្វើទៅបាន។
ជាពិសេសនៅក្នុង 2D ធរណីមាត្រស្ទួន និងធរណីមាត្រដាក់ជាន់គ្នា (nested) គួរតែជៀសវាង ព្រោះវាបង្ខំឱ្យមានការគណនាប្រហោងពហុកោណដែលអាចបណ្តាលឱ្យមានពហុកោណត្រឡប់ក្រឡាប់ (flipped polygons)។
ឧទាហរណ៍សម្រាប់ធរណីមាត្រដាក់ជាន់គ្នា គឺរូបរាង StaticBody2D តូចជាងដែលដាក់ទាំងស្រុងនៅក្នុងព្រំដែននៃរូបរាង StaticBody2D មួយទៀត។

ការ Bake Navigation Mesh Chunks សម្រាប់ពិភពធំៗ
------------------------------------------------

.. figure:: img/navmesh_chunk_build.gif
   :align: center
   :alt: ការបង្កើត navigation mesh chunks

   ការបង្កើត និងធ្វើបច្ចុប្បន្នភាព navigation mesh chunks នីមួយៗនៅពេលដំណើរការ។

.. seealso::

    អ្នកអាចមើលឃើញការ bake navigation mesh chunk ជាក់ស្តែងនៅក្នុងគម្រោងសាកល្បង
    `Navigation Mesh Chunks 2D <https://github.com/godotengine/godot-demo-projects/tree/master/2d/navigation_mesh_chunks>`__
    និង `Navigation Mesh Chunks 3D <https://github.com/godotengine/godot-demo-projects/tree/master/3d/navigation_mesh_chunks>`__។

ដើម្បីជៀសវាងគែមមិនត្រឹមគ្នារវាង region chunks ផ្សេងៗគ្នា navigation meshes មានលក្ខណៈសម្បត្តិសំខាន់ពីរ
សម្រាប់ដំណើរការ baking navigation mesh។ នោះគឺ baking bound និង border size។
រួមគ្នា ពួកវាអាចត្រូវបានប្រើដើម្បីធានាបាននូវគែមតម្រឹមឥតខ្ចោះរវាង region chunks។

.. figure:: img/navmesh_bound_bordersize.webp
   :align: center
   :alt: Navigation mesh chunk ជាមួយ bake bound និង border size

   Navigation mesh chunk ដែលបាន bake ជាមួយ bake bound ឬបាន bake ជាមួយ border size បន្ថែម។

Baking bound ដែលជា :ref:`Rect2<class_Rect2>` តម្រឹមអ័ក្សសម្រាប់ 2D និង :ref:`AABB<class_AABB>` សម្រាប់ 3D
កម្រិតធរណីមាត្រប្រភពដែលបានប្រើដោយបោះបង់ធរណីមាត្រទាំងអស់ដែលនៅខាងក្រៅព្រំដែន។

លក្ខណៈសម្បត្តិ ``baking_rect`` និង ``baking_rect_offset`` របស់ :ref:`NavigationPolygon<class_NavigationPolygon>`
អាចត្រូវបានប្រើដើម្បីបង្កើត និងដាក់ 2D baking bound។

លក្ខណៈសម្បត្តិ ``filter_baking_aabb`` និង ``filter_baking_aabb_offset`` របស់ :ref:`NavigationMesh<class_NavigationMesh>`
អាចត្រូវបានប្រើដើម្បីបង្កើត និងដាក់ 3D baking bound។

ដោយមានតែ baking bound ប៉ុណ្ណោះ បញ្ហាមួយទៀតនៅតែមាន។ Navigation mesh លទ្ធផលនឹង
ជៀសមិនរួចពីការរងផលប៉ះពាល់ដោយ offsets ចាំបាច់ដូចជា ``agent_radius`` ដែលធ្វើឱ្យគែមមិនតម្រឹមត្រឹមត្រូវ។

.. figure:: img/navmesh_chunk_gaps.webp
   :align: center
   :alt: Navigation mesh chunks ដែលមានចន្លោះប្រហោង

   Navigation mesh chunks ដែលមានចន្លោះប្រហោងគួរឱ្យកត់សម្គាល់ដោយសារ baked agent radius offset។

នេះគឺជាកន្លែងដែលលក្ខណៈសម្បត្តិ ``border_size`` សម្រាប់ navigation mesh ចូលខ្លួនមកដោះស្រាយ។ Border size គឺជារឹមខាងក្នុង
ពី baking bound។ លក្ខណៈសំខាន់នៃ border size គឺថាវាមិនរងផលប៉ះពាល់ដោយ
offsets និង postprocessing ភាគច្រើនដូចជា ``agent_radius`` នោះទេ។

ជំនួសឱ្យការបោះបង់ធរណីមាត្រប្រភព border size បោះបង់ផ្នែកនៃផ្ទៃចុងក្រោយនៃ navigation mesh ដែលបាន bake។
ប្រសិនបើ baking bound ធំគ្រប់គ្រាន់ border size អាចដកចេញនូវផ្នែកផ្ទៃដែលមានបញ្ហា
ដើម្បីឱ្យនៅសល់តែទំហំ chunk ដែលបានគ្រោងទុកប៉ុណ្ណោះ។

.. figure:: img/navmesh_chunks.webp
   :align: center
   :alt: Navigation mesh chunks ដែលគ្មានចន្លោះប្រហោង

   Navigation mesh chunks ដែលមានគែមតម្រឹម និងគ្មានចន្លោះប្រហោង។

.. note::

    Baking bounds ត្រូវតែធំគ្រប់គ្រាន់ដើម្បីរួមបញ្ចូលបរិមាណធរណីមាត្រប្រភពសមរម្យពី chunks ជិតខាងទាំងអស់។

.. warning::

    នៅក្នុង 3D មុខងារនៃ border size ត្រូវបានកម្រិតត្រឹមអ័ក្ស xz ប៉ុណ្ណោះ។

បញ្ហាទូទៅនៃការ Bake Navigation Mesh
-------------------------------------

មានបញ្ហាអ្នកប្រើប្រាស់ទូទៅមួយចំនួន និងការប្រុងប្រយ័ត្នសំខាន់ៗដែលត្រូវពិចារណានៅពេលបង្កើត ឬ bake navigation meshes។

- ការ bake navigation mesh បង្កើតបញ្ហា frame rate នៅពេលដំណើរការ
    ការ bake navigation mesh តាមលំនាំដើមត្រូវបានធ្វើនៅលើ background thread ដូច្នេះដរាបណា platform គាំទ្រ threads ការ baking ពិតប្រាកដគឺ
    កម្រជាប្រភពនៃបញ្ហាដំណើរការណាស់ (ដោយសន្មតថាធរណីមាត្រមានទំហំ និងភាពស្មុគស្មាញសមរម្យសម្រាប់ runtime rebakes)។

    ប្រភពទូទៅសម្រាប់បញ្ហាដំណើរការនៅពេលដំណើរការ គឺជំហានវិភាគសម្រាប់ធរណីមាត្រប្រភពដែលពាក់ព័ន្ធនឹង nodes និង SceneTree។
    SceneTree មិនមែនជា thread-safe ទេ ដូច្នេះ nodes ទាំងអស់ត្រូវតែវិភាគនៅលើ main thread។
    Nodes មួយចំនួនដែលមានទិន្នន័យច្រើនអាចធ្ងន់ និងយឺតណាស់ក្នុងការវិភាគនៅពេលដំណើរការ ឧទាហរណ៍ TileMap មានពហុកោណមួយ ឬច្រើនសម្រាប់រាល់ក្រឡាដែលបានប្រើ និង TileMapLayer នីមួយៗដើម្បីវិភាគ។
    Nodes ដែលផ្ទុក meshes ត្រូវការស្នើសុំទិន្នន័យពី RenderingServer ដែលធ្វើឱ្យការបង្ហាញរូបភាពរអាក់រអួលក្នុងដំណើរការ។

    ដើម្បីបង្កើនប្រសិទ្ធភាព សូមប្រើរូបរាងដែលបានធ្វើឱ្យប្រសើរជាងមុន ឧទាហរណ៍ រូបរាងប៉ះទង្គិចលើ visual meshes លម្អិត ហើយបញ្ចូល និងសម្រួលធរណីមាត្រឱ្យបានច្រើនតាមដែលអាចធ្វើទៅបានជាមុន។
    ប្រសិនបើគ្មានអ្វីជួយបានទេ កុំវិភាគ SceneTree ហើយបន្ថែមធរណីមាត្រប្រភពតាមនីតិវិធីជាមួយស្គ្រីប។ ប្រសិនបើមានតែអារេទិន្នន័យសុទ្ធប៉ុណ្ណោះត្រូវបានប្រើជាធរណីមាត្រប្រភព ដំណើរការ baking ទាំងមូលអាចត្រូវបានធ្វើនៅលើ background thread។

- Navigation mesh បង្កើតប្រហោងដោយអចេតនាក្នុង 2D។
    ការ bake navigation mesh ក្នុង 2D ត្រូវបានធ្វើដោយការធ្វើប្រតិបត្តិការកាត់ពហុកោណដោយផ្អែកលើផ្លូវគ្រោង (outline paths)។
    ពហុកោណដែលមាន "ប្រហោង" គឺជាភាពចាំបាច់ដើម្បីបង្កើតពហុកោណ 2D ដែលស្មុគស្មាញជាងមុន ប៉ុន្តែអាចក្លាយជាមិនអាចទស្សន៍ទាយបានសម្រាប់អ្នកប្រើប្រាស់ដែលមានរូបរាងស្មុគស្មាញជាច្រើនពាក់ព័ន្ធ។

    ដើម្បីជៀសវាងបញ្ហាដែលមិនបានរំពឹងទុកជាមួយការគណនាប្រហោងពហុកោណ សូមជៀសវាងការដាក់គ្រោងណាមួយនៅខាងក្នុងគ្រោងផ្សេងទៀតនៃប្រភេទដូចគ្នា (អាចឆ្លងកាត់បាន / ឧបសគ្គ)។
    នេះរួមបញ្ចូលទាំងរូបរាងដែលបានវិភាគពី nodes។ ឧទាហរណ៍ ការដាក់រូបរាង StaticBody2D តូចជាងនៅខាងក្នុងរូបរាង StaticBody2D ធំជាងអាចបណ្តាលឱ្យពហុកោណលទ្ធផលត្រូវបានត្រឡប់ក្រឡាប់។

- Navigation mesh លេចឡើងនៅខាងក្នុងធរណីមាត្រក្នុង 3D។
    ការ bake navigation mesh ក្នុង 3D មិនមានគំនិតអំពី "ខាងក្នុង" ទេ។ ក្រឡា voxel ដែលប្រើដើម្បី rasterize ធរណីមាត្រគឺត្រូវបានកាន់កាប់ ឬមិនត្រូវបានកាន់កាប់។
    ដកធរណីមាត្រដែលនៅលើដីខាងក្នុងធរណីមាត្រផ្សេងទៀតចេញ។ ប្រសិនបើមិនអាចទៅរួចទេ បន្ថែមធរណីមាត្រ "dummy" តូចជាងនៅខាងក្នុងដោយមានត្រីកោណតិចបំផុតតាមដែលអាចធ្វើទៅបាន ដើម្បីឱ្យក្រឡា
    ត្រូវបានកាន់កាប់ដោយអ្វីមួយ។

    រូបរាង :ref:`NavigationObstacle3D<class_NavigationObstacle3D>` ដែលបានកំណត់ឱ្យ bake ជាមួយ navigation mesh ក៏អាចត្រូវបានប្រើដើម្បីបោះបង់ធរណីមាត្រផងដែរ។

.. figure:: img/nav_mesh_obstacles_discard.webp
   :align: center
   :alt: NavigationObstacle3D បោះបង់ធរណីមាត្រដែលមិនចង់បាន

   រូបរាង NavigationObstacle3D អាចត្រូវបានប្រើដើម្បីបោះបង់ផ្នែក navigation mesh ដែលមិនចង់បាន។

គំរូស្គ្រីប Navigation Mesh
----------------------------

ស្គ្រីបខាងក្រោមប្រើ NavigationServer ដើម្បីវិភាគធរណីមាត្រប្រភពពី scene tree, bake navigation mesh និងធ្វើបច្ចុប្បន្នភាពតំបន់រុករកជាមួយ navigation mesh ដែលបានធ្វើបច្ចុប្បន្នភាព។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    var navigation_mesh: NavigationPolygon
    var source_geometry : NavigationMeshSourceGeometryData2D
    var callback_parsing : Callable
    var callback_baking : Callable
    var region_rid: RID

    func _ready() -> void:
        navigation_mesh = NavigationPolygon.new()
        navigation_mesh.agent_radius = 10.0
        source_geometry = NavigationMeshSourceGeometryData2D.new()
        callback_parsing = on_parsing_done
        callback_baking = on_baking_done
        region_rid = NavigationServer2D.region_create()

        # Enable the region and set it to the default navigation map.
        NavigationServer2D.region_set_enabled(region_rid, true)
        NavigationServer2D.region_set_map(region_rid, get_world_2d().get_navigation_map())

        # Some mega-nodes like TileMap are often not ready on the first frame.
        # Also the parsing needs to happen on the main-thread.
        # So do a deferred call to avoid common parsing issues.
        parse_source_geometry.call_deferred()

    func parse_source_geometry() -> void:
        source_geometry.clear()
        var root_node: Node2D = self

        # Parse the obstruction outlines from all child nodes of the root node by default.
        NavigationServer2D.parse_source_geometry_data(
            navigation_mesh,
            source_geometry,
            root_node,
            callback_parsing
        )

    func on_parsing_done() -> void:
        # If we did not parse a TileMap with navigation mesh cells we may now only
        # have obstruction outlines so add at least one traversable outline
        # so the obstructions outlines have something to "cut" into.
        source_geometry.add_traversable_outline(PackedVector2Array([
            Vector2(0.0, 0.0),
            Vector2(500.0, 0.0),
            Vector2(500.0, 500.0),
            Vector2(0.0, 500.0)
        ]))

        # Bake the navigation mesh on a thread with the source geometry data.
        NavigationServer2D.bake_from_source_geometry_data_async(
            navigation_mesh,
            source_geometry,
            callback_baking
        )

    func on_baking_done() -> void:
        # Update the region with the updated navigation mesh.
        NavigationServer2D.region_set_navigation_polygon(region_rid, navigation_mesh)

 .. code-tab:: csharp 2D C#

    using Godot;

    public partial class MyNode2D : Node2D
    {
        private NavigationPolygon _navigationMesh;
        private NavigationMeshSourceGeometryData2D _sourceGeometry;
        private Callable _callbackParsing;
        private Callable _callbackBaking;
        private Rid _regionRid;

        public override void _Ready()
        {
            _navigationMesh = new NavigationPolygon();
            _navigationMesh.AgentRadius = 10.0f;
            _sourceGeometry = new NavigationMeshSourceGeometryData2D();
            _callbackParsing = Callable.From(OnParsingDone);
            _callbackBaking = Callable.From(OnBakingDone);
            _regionRid = NavigationServer2D.RegionCreate();

            // Enable the region and set it to the default navigation map.
            NavigationServer2D.RegionSetEnabled(_regionRid, true);
            NavigationServer2D.RegionSetMap(_regionRid, GetWorld2D().NavigationMap);

            // Some mega-nodes like TileMap are often not ready on the first frame.
            // Also the parsing needs to happen on the main-thread.
            // So do a deferred call to avoid common parsing issues.
            CallDeferred(MethodName.ParseSourceGeometry);
        }

        private void ParseSourceGeometry()
        {
            _sourceGeometry.Clear();
            Node2D rootNode = this;

            // Parse the obstruction outlines from all child nodes of the root node by default.
            NavigationServer2D.ParseSourceGeometryData(
                _navigationMesh,
                _sourceGeometry,
                rootNode,
                _callbackParsing
            );
        }

        private void OnParsingDone()
        {
            // If we did not parse a TileMap with navigation mesh cells we may now only
            // have obstruction outlines so add at least one traversable outline
            // so the obstructions outlines have something to "cut" into.
            _sourceGeometry.AddTraversableOutline(
            [
                new Vector2(0.0f, 0.0f),
                new Vector2(500.0f, 0.0f),
                new Vector2(500.0f, 500.0f),
                new Vector2(0.0f, 500.0f),
            ]);

            // Bake the navigation mesh on a thread with the source geometry data.
            NavigationServer2D.BakeFromSourceGeometryDataAsync(_navigationMesh, _sourceGeometry, _callbackBaking);
        }

        private void OnBakingDone()
        {
            // Update the region with the updated navigation mesh.
            NavigationServer2D.RegionSetNavigationPolygon(_regionRid, _navigationMesh);
        }
    }


 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    var navigation_mesh: NavigationMesh
    var source_geometry : NavigationMeshSourceGeometryData3D
    var callback_parsing : Callable
    var callback_baking : Callable
    var region_rid: RID

    func _ready() -> void:
        navigation_mesh = NavigationMesh.new()
        navigation_mesh.agent_radius = 0.5
        source_geometry = NavigationMeshSourceGeometryData3D.new()
        callback_parsing = on_parsing_done
        callback_baking = on_baking_done
        region_rid = NavigationServer3D.region_create()

        # Enable the region and set it to the default navigation map.
        NavigationServer3D.region_set_enabled(region_rid, true)
        NavigationServer3D.region_set_map(region_rid, get_world_3d().get_navigation_map())

        # Some mega-nodes like GridMap are often not ready on the first frame.
        # Also the parsing needs to happen on the main-thread.
        # So do a deferred call to avoid common parsing issues.
        parse_source_geometry.call_deferred()

    func parse_source_geometry() -> void:
        source_geometry.clear()
        var root_node: Node3D = self

        # Parse the geometry from all mesh child nodes of the root node by default.
        NavigationServer3D.parse_source_geometry_data(
            navigation_mesh,
            source_geometry,
            root_node,
            callback_parsing
        )

    func on_parsing_done() -> void:
        # Bake the navigation mesh on a thread with the source geometry data.
        NavigationServer3D.bake_from_source_geometry_data_async(
            navigation_mesh,
            source_geometry,
            callback_baking
        )

    func on_baking_done() -> void:
        # Update the region with the updated navigation mesh.
        NavigationServer3D.region_set_navigation_mesh(region_rid, navigation_mesh)

 .. code-tab:: csharp 3D C#

    using Godot;

    public partial class MyNode3D : Node3D
    {
        private NavigationMesh _navigationMesh;
        private NavigationMeshSourceGeometryData3D _sourceGeometry;
        private Callable _callbackParsing;
        private Callable _callbackBaking;
        private Rid _regionRid;

        public override void _Ready()
        {
            _navigationMesh = new NavigationMesh();
            _navigationMesh.AgentRadius = 0.5f;
            _sourceGeometry = new NavigationMeshSourceGeometryData3D();
            _callbackParsing = Callable.From(OnParsingDone);
            _callbackBaking = Callable.From(OnBakingDone);
            _regionRid = NavigationServer3D.RegionCreate();

            // Enable the region and set it to the default navigation map.
            NavigationServer3D.RegionSetEnabled(_regionRid, true);
            NavigationServer3D.RegionSetMap(_regionRid, GetWorld3D().NavigationMap);

            // Some mega-nodes like GridMap are often not ready on the first frame.
            // Also the parsing needs to happen on the main-thread.
            // So do a deferred call to avoid common parsing issues.
            CallDeferred(MethodName.ParseSourceGeometry);
        }

        private void ParseSourceGeometry ()
        {
            _sourceGeometry.Clear();
            Node3D rootNode = this;

            // Parse the geometry from all mesh child nodes of the root node by default.
            NavigationServer3D.ParseSourceGeometryData(
                _navigationMesh,
                _sourceGeometry,
                rootNode,
                _callbackParsing
            );
        }

        private void OnParsingDone()
        {
            // Bake the navigation mesh on a thread with the source geometry data.
            NavigationServer3D.BakeFromSourceGeometryDataAsync(_navigationMesh, _sourceGeometry, _callbackBaking);
        }

        private void OnBakingDone()
        {
            // Update the region with the updated navigation mesh.
            NavigationServer3D.RegionSetNavigationMesh(_regionRid, _navigationMesh);
        }
    }

ស្គ្រីបខាងក្រោមប្រើ NavigationServer ដើម្បីធ្វើបច្ចុប្បន្នភាពតំបន់រុករកជាមួយទិន្នន័យ navigation mesh ដែលបានបង្កើតតាមនីតិវិធី។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    var navigation_mesh: NavigationPolygon
    var region_rid: RID

    func _ready() -> void:
        navigation_mesh = NavigationPolygon.new()
        region_rid = NavigationServer2D.region_create()

        # Enable the region and set it to the default navigation map.
        NavigationServer2D.region_set_enabled(region_rid, true)
        NavigationServer2D.region_set_map(region_rid, get_world_2d().get_navigation_map())

        # Add vertices for a convex polygon.
        navigation_mesh.vertices = PackedVector2Array([
            Vector2(0.0, 0.0),
            Vector2(100.0, 0.0),
            Vector2(100.0, 100.0),
            Vector2(0.0, 100.0),
        ])

        # Add indices for the polygon.
        navigation_mesh.add_polygon(
            PackedInt32Array([0, 1, 2, 3])
        )

        NavigationServer2D.region_set_navigation_polygon(region_rid, navigation_mesh)

 .. code-tab:: csharp 2D C#

    using Godot;

    public partial class MyNode2D : Node2D
    {
        private NavigationPolygon _navigationMesh;
        private Rid _regionRid;

        public override void _Ready()
        {
            _navigationMesh = new NavigationPolygon();
            _regionRid = NavigationServer2D.RegionCreate();

            // Enable the region and set it to the default navigation map.
            NavigationServer2D.RegionSetEnabled(_regionRid, true);
            NavigationServer2D.RegionSetMap(_regionRid, GetWorld2D().NavigationMap);

            // Add vertices for a convex polygon.
            _navigationMesh.Vertices =
            [
                new Vector2(0, 0),
                new Vector2(100.0f, 0),
                new Vector2(100.0f, 100.0f),
                new Vector2(0, 100.0f),
            ];

            // Add indices for the polygon.
            _navigationMesh.AddPolygon([0, 1, 2, 3]);

            NavigationServer2D.RegionSetNavigationPolygon(_regionRid, _navigationMesh);
        }
    }


 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    var navigation_mesh: NavigationMesh
    var region_rid: RID

    func _ready() -> void:
        navigation_mesh = NavigationMesh.new()
        region_rid = NavigationServer3D.region_create()

        # Enable the region and set it to the default navigation map.
        NavigationServer3D.region_set_enabled(region_rid, true)
        NavigationServer3D.region_set_map(region_rid, get_world_3d().get_navigation_map())

        # Add vertices for a convex polygon.
        navigation_mesh.vertices = PackedVector3Array([
            Vector3(-1.0, 0.0, 1.0),
            Vector3(1.0, 0.0, 1.0),
            Vector3(1.0, 0.0, -1.0),
            Vector3(-1.0, 0.0, -1.0),
        ])

        # Add indices for the polygon.
        navigation_mesh.add_polygon(
            PackedInt32Array([0, 1, 2, 3])
        )

        NavigationServer3D.region_set_navigation_mesh(region_rid, navigation_mesh)

 .. code-tab:: csharp 3D C#

    using Godot;

    public partial class MyNode3D : Node3D
    {
        private NavigationMesh _navigationMesh;
        private Rid _regionRid;

        public override void _Ready()
        {
            _navigationMesh = new NavigationMesh();
            _regionRid = NavigationServer3D.RegionCreate();

            // Enable the region and set it to the default navigation map.
            NavigationServer3D.RegionSetEnabled(_regionRid, true);
            NavigationServer3D.RegionSetMap(_regionRid, GetWorld3D().NavigationMap);

            // Add vertices for a convex polygon.
            _navigationMesh.Vertices =
            [
                new Vector3(-1.0f, 0.0f, 1.0f),
                new Vector3(1.0f, 0.0f, 1.0f),
                new Vector3(1.0f, 0.0f, -1.0f),
                new Vector3(-1.0f, 0.0f, -1.0f),
            ];

            // Add indices for the polygon.
            _navigationMesh.AddPolygon([0, 1, 2, 3]);

            NavigationServer3D.RegionSetNavigationMesh(_regionRid, _navigationMesh);
        }
    }
