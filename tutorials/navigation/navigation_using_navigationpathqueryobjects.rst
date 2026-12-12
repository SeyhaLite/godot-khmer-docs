.. _doc_navigation_using_navigationpathqueryobjects:

ការប្រើប្រាស់ NavigationPathQueryObjects
========================================

.. tip::

    ប៉ារ៉ាម៉ែត្រសំណួររកផ្លូវបង្ហាញជម្រើសផ្សេងៗដើម្បីបង្កើនប្រសិទ្ធភាពការរកផ្លូវ ឬកាត់បន្ថយការប្រើប្រាស់អង្គចងចាំ។

    ពួកវាបំពេញតម្រូវការរកផ្លូវកម្រិតខ្ពស់ដែល high-level nodes មិនអាចគ្របដណ្តប់បានជានិច្ចនោះទេ។

    សូមមើលផ្នែកជម្រើសរៀងៗខ្លួនខាងក្រោម។

``NavigationPathQueryObjects`` អាចត្រូវបានប្រើរួមគ្នាជាមួយ ``NavigationServer.query_path()``
ដើម្បីទទួលបានផ្លូវរុករកដែលបាន **ប្ដូរតាមបំណង** យ៉ាងខ្លាំង រួមទាំង **ទិន្នន័យមេតា (metadata)** ស្រេចចិត្តអំពីផ្លូវ។

វាត្រូវការការរៀបចំច្រើនជាងបើប្រៀបធៀបទៅនឹងការទទួលបាន NavigationPath ធម្មតា ប៉ុន្តែអនុញ្ញាតឱ្យអ្នកកែសម្រួល
ការរកផ្លូវ និងទិន្នន័យផ្លូវដែលបានផ្តល់ឱ្យទៅតាមតម្រូវការផ្សេងៗគ្នានៃគម្រោង។

NavigationPathQueryObjects មានវត្ថុមួយគូ គឺវត្ថុ ``NavigationPathQueryParameters`` ដែលផ្ទុកជម្រើសប្ដូរតាមបំណង
សម្រាប់សំណួរ និងវត្ថុ ``NavigationPathQueryResult`` ដែលទទួលបានការធ្វើបច្ចុប្បន្នភាព (ជាប្រចាំ) ជាមួយនឹងផ្លូវលទ្ធផល និងទិន្នន័យមេតាពីសំណួរ។

កំណែ 2D និង 3D នៃ ``NavigationPathQueryParameters`` អាចរកបានជា
:ref:`NavigationPathQueryParameters2D<class_NavigationPathQueryParameters2D>` និង
:ref:`NavigationPathQueryParameters3D<class_NavigationPathQueryParameters3D>` រៀងៗខ្លួន។

កំណែ 2D និង 3D នៃ ``NavigationPathQueryResult`` អាចរកបានជា
:ref:`NavigationPathQueryResult2D<class_NavigationPathQueryResult2D>` និង
:ref:`NavigationPathQueryResult3D<class_NavigationPathQueryResult3D>` រៀងៗខ្លួន។

ការបង្កើតសំណួររកផ្លូវមូលដ្ឋាន
-----------------------------

ទាំង parameters និង result ត្រូវបានប្រើជាគូជាមួយអនុគមន៍ ``NavigationServer.query_path()``។

សម្រាប់ជម្រើសប្ដូរតាមបំណងដែលមាន សូមមើលបន្ថែមខាងក្រោម។ សូមមើលផងដែរនូវការពិពណ៌នាសម្រាប់ប៉ារ៉ាម៉ែត្រនីមួយៗនៅក្នុង class reference។

ខណៈពេលដែលមិនមែនជាតម្រូវការតឹងរ៉ឹង វត្ថុទាំងពីរត្រូវបានបម្រុងទុកឱ្យបង្កើតម្តងជាមុន រក្សាទុកក្នុង
អថេរអចិន្ត្រៃយ៍សម្រាប់ភ្នាក់ងារ និងប្រើឡើងវិញសម្រាប់រាល់សំណួររកផ្លូវបន្តបន្ទាប់ជាមួយនឹងប៉ារ៉ាម៉ែត្រដែលបានធ្វើបច្ចុប្បន្នភាព។

ការប្រើប្រាស់វត្ថុដូចគ្នាឡើងវិញធ្វើអោយប្រសើរឡើងនូវដំណើរការ នៅពេលបង្កើតវត្ថុ ឬបែងចែកអង្គចងចាំញឹកញាប់។

ស្គ្រីបខាងក្រោមបង្កើតវត្ថុ និងផ្តល់នូវអនុគមន៍ ``query_path()`` ដើម្បីបង្កើតផ្លូវរុករកថ្មី។
ផ្លូវលទ្ធផលគឺដូចគ្នាបេះបិទទៅនឹងការប្រើប្រាស់ ``NavigationServer.map_get_path()`` ខណៈពេលដែលប្រើប្រាស់វត្ថុឡើងវិញ។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    # Prepare query objects.
    var query_parameters := NavigationPathQueryParameters2D.new()
    var query_result := NavigationPathQueryResult2D.new()

    func query_path(p_start_position: Vector2, p_target_position: Vector2, p_navigation_layers: int = 1) -> PackedVector2Array:
        if not is_inside_tree():
            return PackedVector2Array()

        var map: RID = get_world_2d().get_navigation_map()

        if NavigationServer2D.map_get_iteration_id(map) == 0:
            # This map has never synced and is empty, no point in querying it.
            return PackedVector2Array()

        query_parameters.map = map
        query_parameters.start_position = p_start_position
        query_parameters.target_position = p_target_position
        query_parameters.navigation_layers = p_navigation_layers

        NavigationServer2D.query_path(query_parameters, query_result)
        var path: PackedVector2Array = query_result.get_path()

        return path

 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    # Prepare query objects.
    var query_parameters := NavigationPathQueryParameters3D.new()
    var query_result := NavigationPathQueryResult3D.new()

    func query_path(p_start_position: Vector3, p_target_position: Vector3, p_navigation_layers: int = 1) -> PackedVector3Array:
        if not is_inside_tree():
            return PackedVector3Array()

        var map: RID = get_world_3d().get_navigation_map()

        if NavigationServer3D.map_get_iteration_id(map) == 0:
            # This map has never synced and is empty, no point in querying it.
            return PackedVector3Array()

        query_parameters.map = map
        query_parameters.start_position = p_start_position
        query_parameters.target_position = p_target_position
        query_parameters.navigation_layers = p_navigation_layers

        NavigationServer3D.query_path(query_parameters, query_result)
        var path: PackedVector3Array = query_result.get_path()

        return path

ជម្រើសដំណើរការផ្លូវបន្ទាប់ (Path postprocessing options)
--------------------------------------------------------

.. figure:: img/path_postprocess_diff.webp
   :align: center
   :alt: ភាពខុសគ្នានៃការដំណើរការផ្លូវបន្ទាប់ អាស្រ័យលើប្លង់ពហុកោណ navigation mesh

   ភាពខុសគ្នានៃការដំណើរការផ្លូវបន្ទាប់ អាស្រ័យលើប្លង់ពហុកោណ navigation mesh។

ការស្វែងរកសំណួររកផ្លូវធ្វើដំណើរពីគែមពហុកោណ navigation mesh ដែលជិតបំផុតទៅគែមដែលជិតបំផុតតាមបណ្តោយពហុកោណដែលមាន។
ប្រសិនបើអាច វាបង្កើតច្រកពហុកោណឆ្ពោះទៅកាន់ពហុកោណទីតាំងគោលដៅ។

ផ្លូវច្រកពហុកោណ "ស្វែងរក" ឆៅនេះមិនត្រូវបានធ្វើឱ្យប្រសើរខ្លាំងទេ ហើយជាធម្មតាមិនសូវសមសម្រាប់ភ្នាក់ងារធ្វើដំណើរតាមឡើយ។
ឧទាហរណ៍ ចំណុចគែមដែលជិតបំផុតនៅលើពហុកោណ navigation mesh អាចបណ្តាលឱ្យមានផ្លូវវាងដ៏ធំសម្រាប់ភ្នាក់ងារនៅលើពហុកោណធំជាង។
ដើម្បីកែលម្អគុណភាពនៃផ្លូវដែលត្រឡប់ដោយសំណួរ ជម្រើស ``path_postprocessing`` ផ្សេងៗមាន។

- ការដំណើរការបន្ទាប់ ``PATH_POSTPROCESSING_CORRIDORFUNNEL`` បង្រួមផ្លូវឱ្យខ្លីដោយបង្វែរផ្លូវជុំវិញជ្រុង **នៅខាងក្នុងច្រកពហុកោណដែលមាន**។

  នេះគឺជាការដំណើរការបន្ទាប់លំនាំដើម ហើយជាធម្មតាក៏មានប្រយោជន៍បំផុតដែរ ព្រោះវាផ្តល់លទ្ធផលផ្លូវខ្លីបំផុត **នៅខាងក្នុងច្រកពហុកោណដែលមាន**។
  ប្រសិនបើច្រកពហុកោណមិនល្អស្រាប់ ឧទាហរណ៍ ដោយសារប្លង់ navigation mesh មិនល្អ
  funnel អាចទាញទៅកាន់ជ្រុងពហុកោណដែលមិនបានរំពឹងទុក ដែលបណ្តាលឱ្យមានផ្លូវវាង។

- ការដំណើរការបន្ទាប់ ``PATH_POSTPROCESSING_EDGECENTERED`` បង្ខំឱ្យចំណុចផ្លូវទាំងអស់ត្រូវបានដាក់នៅចំកណ្តាលនៃគែមពហុកោណដែលបានឆ្លងកាត់ **នៅខាងក្នុងច្រកពហុកោណដែលមាន**។

  ការដំណើរការបន្ទាប់នេះជាធម្មតាមានប្រយោជន៍តែនៅពេលប្រើជាមួយពហុកោណ navigation mesh ដូចក្បឿង (tile-like) ដែលមាន
  ទំហំស្មើគ្នាទាំងអស់ ហើយដែលការដើរតាមផ្លូវដែលរំពឹងទុកក៏ត្រូវបានកម្រិតត្រឹមកណ្តាលក្រឡាផងដែរ
  ឧទាហរណ៍ ហ្គេម grid ធម្មតាដែលមានចលនាកម្រិតត្រឹមកណ្តាលក្រឡា grid។

- ការដំណើរការបន្ទាប់ ``PATH_POSTPROCESSING_NONE`` ត្រឡប់ផ្លូវដូចដែលការរកផ្លូវបានធ្វើដំណើរ **នៅខាងក្នុងច្រកពហុកោណដែលមាន**។

  ការដំណើរការបន្ទាប់នេះមានប្រយោជន៍ខ្លាំងសម្រាប់ការ debug ព្រោះវាបង្ហាញពីរបៀបដែលការស្វែងរកផ្លូវបានធ្វើដំណើរពីចំណុចគែមជិតបំផុតទៅចំណុចគែមជិតបំផុត និងពហុកោណណាខ្លះដែលវាបានជ្រើសរើស។
  លទ្ធផលផ្លូវដែលមិនបានរំពឹងទុក ឬមិនល្អជាច្រើនអាចត្រូវបានពន្យល់ភ្លាមៗដោយមើលផ្លូវឆៅ និងច្រកពហុកោណនេះ។

ការសម្រួលផ្លូវ (Path simplification)
------------------------------------

.. tip::

    ការសម្រួលផ្លូវអាចជួយដល់ការបង្វែរទិសដៅភ្នាក់ងារ ឬភ្នាក់ងារដែលញ័រនៅលើគែមពហុកោណស្តើង។

.. figure:: img/path_simplification_diff.webp
   :align: center
   :alt: ភាពខុសគ្នានៃចំណុចផ្លូវដោយមាន ឬគ្មានការសម្រួលផ្លូវ

   ភាពខុសគ្នានៃចំណុចផ្លូវដោយមាន ឬគ្មានការសម្រួលផ្លូវ។

ប្រសិនបើ ``simplify_path`` ត្រូវបានបើក ទម្រង់មួយនៃក្បួនដោះស្រាយសម្រួលផ្លូវ Ramer-Douglas-Peucker ត្រូវបានអនុវត្តទៅលើផ្លូវ។
ក្បួនដោះស្រាយនេះធ្វើឱ្យផ្លូវត្រង់ដោយដកចេញនូវចំណុចផ្លូវដែលមិនសូវពាក់ព័ន្ធ អាស្រ័យលើ ``simplify_epsilon`` ដែលបានប្រើ។

ការសម្រួលផ្លូវជួយដោះស្រាយបញ្ហាចលនាភ្នាក់ងារគ្រប់ប្រភេទនៅក្នុង "ទីវាលទំនេរ" ដែលបណ្តាលមកពីការមានគែមពហុកោណដែលមិនចាំបាច់ជាច្រើន។
ឧទាហរណ៍ terrain mesh នៅពេល baked ទៅជា navigation mesh អាចបណ្តាលឱ្យមានចំនួនពហុកោណច្រើនហួសហេតុ ដោយសារការប្រែប្រួលកម្ពស់តិចតួចទាំងអស់ (ប៉ុន្តែស្ទើរតែគ្មានន័យសម្រាប់ការរកផ្លូវ) នៅក្នុងដី។

ការសម្រួលផ្លូវក៏ជួយដល់ភ្នាក់ងារ "steering" ផងដែរ ព្រោះពួកវាមានតែចំណុចផ្លូវជ្រុងសំខាន់ៗប៉ុណ្ណោះដើម្បីតម្រង់ទៅរក។

.. Warning::

    ការសម្រួលផ្លូវគឺជាការដំណើរការបន្ទាប់ចុងក្រោយបន្ថែមនៃផ្លូវ។ វាបន្ថែមការចំណាយដំណើរការបន្ថែមទៅលើសំណួរ ដូច្នេះសូមបើកតែនៅពេលដែលត្រូវការពិតប្រាកដប៉ុណ្ណោះ។

.. note::

    ការសម្រួលផ្លូវត្រូវបានបង្ហាញនៅលើ NavigationServer ជាអនុគមន៍ទូទៅ។ វាក៏អាចត្រូវបានប្រើនៅខាងក្រៅសំណួររកផ្លូវសម្រាប់អារេទីតាំងគ្រប់ប្រភេទផងដែរ។

ទិន្នន័យមេតាផ្លូវ (Path metadata)
---------------------------------

.. tip::

    ការបិទជម្រើសទិន្នន័យមេតាផ្លូវដែលមិនត្រូវការអាចធ្វើអោយប្រសើរឡើងនូវដំណើរការ និងកាត់បន្ថយការប្រើប្រាស់អង្គចងចាំ។

សំណួររកផ្លូវអាចត្រឡប់ទិន្នន័យមេតាបន្ថែមសម្រាប់គ្រប់ចំណុចផ្លូវ។

- ទង់ ``PATH_METADATA_INCLUDE_TYPES`` ប្រមូលអារេដែលមានព័ត៌មាន primitive អំពីម្ចាស់ចំណុច ឧទាហរណ៍ ថាតើចំណុចមួយជាកម្មសិទ្ធិរបស់តំបន់ ឬតំណ។
- ទង់ ``PATH_METADATA_INCLUDE_RIDS`` ប្រមូលអារេដែលមាន :ref:`RIDs<class_RID>` នៃម្ចាស់ចំណុច។ អាស្រ័យលើ primitive នៃម្ចាស់ចំណុច RIDs ទាំងនេះអាចត្រូវបានប្រើជាមួយអនុគមន៍ NavigationServer ផ្សេងៗដែលទាក់ទងនឹងតំបន់ ឬតំណ។
- ទង់ ``PATH_METADATA_INCLUDE_OWNERS`` ប្រមូលអារេដែលមាន ``ObjectIDs`` នៃម្ចាស់ចំណុច។ Object IDs ទាំងនេះអាចត្រូវបានប្រើជាមួយ :ref:`@GlobalScope.instance_from_id()<class_@GlobalScope_method_instance_from_id>` ដើម្បីទាញយក node នៅពីក្រោយ object instance នោះ ឧទាហរណ៍ NavigationRegion ឬ NavigationLink node។

តាមលំនាំដើម ទិន្នន័យមេតាផ្លូវទាំងអស់ត្រូវបានប្រមូល ព្រោះទិន្នន័យមេតានេះអាចមានសារៈសំខាន់សម្រាប់ការលេងហ្គេមរុករកកម្រិតខ្ពស់។

- ឧទាហរណ៍ ដើម្បីដឹងថាចំណុចផ្លូវណាផ្គូផ្គងទៅនឹងវត្ថុ ឬម្ចាស់ node ណានៅខាងក្នុង SceneTree។
- ឧទាហរណ៍ ដើម្បីដឹងថាតើចំណុចផ្លូវមួយជាការចាប់ផ្តើម ឬបញ្ចប់នៃ navigation link ដែលតម្រូវឱ្យមាន scripted takeover។

សម្រាប់ការប្រើប្រាស់ផ្លូវមូលដ្ឋានបំផុត ទិន្នន័យមេតាមិនតែងតែត្រូវការទេ។
ការប្រមូលទិន្នន័យមេតាផ្លូវអាចត្រូវបានបិទដោយជ្រើសរើសដើម្បីទទួលបានដំណើរការបន្ថែម និងកាត់បន្ថយការប្រើប្រាស់អង្គចងចាំ។

ការដកចេញ ឬរាប់បញ្ចូលតំបន់
--------------------------

.. tip::

    តម្រងតំបន់ (Region filters) អាចជួយយ៉ាងខ្លាំងដល់ដំណើរការនៅលើផែនទីរុករកធំៗដែលត្រូវបានបែងចែកជាតំបន់។

ប៉ារ៉ាម៉ែត្រសំណួរអនុញ្ញាតឱ្យកម្រិតការរកផ្លូវទៅកាន់ navigation meshes នៃតំបន់ជាក់លាក់។

ប្រសិនបើផែនទីរុករកធំមួយត្រូវបានបែងចែកយ៉ាងល្អទៅជាតំបន់តូចៗ នេះអាចជួយយ៉ាងខ្លាំងដល់ដំណើរការ ព្រោះ
សំណួរអាចរំលងពហុកោណមួយចំនួនធំនៅក្នុងការត្រួតពិនិត្យដំបូងបំផុតមួយក្នុងការស្វែងរកផ្លូវ។

- តាមលំនាំដើម និងប្រសិនបើទុកឱ្យនៅទទេ តំបន់ទាំងអស់នៃផែនទីរុករកដែលបានសួរត្រូវបានរាប់បញ្ចូល។
- ប្រសិនបើតំបន់ :ref:`RID<class_RID>` ត្រូវបានបន្ថែមទៅក្នុងអារេ ``excluded_regions`` នោះ navigation mesh របស់តំបន់នឹងត្រូវបានមិនអើពើនៅក្នុងការស្វែងរកផ្លូវ។
- ប្រសិនបើតំបន់ :ref:`RID<class_RID>` ត្រូវបានបន្ថែមទៅក្នុងអារេ ``included_regions`` នោះ navigation mesh របស់តំបន់នឹងត្រូវបានពិចារណានៅក្នុងការស្វែងរកផ្លូវ ហើយតំបន់ផ្សេងទៀតទាំងអស់ដែលមិនត្រូវបានរាប់បញ្ចូលក៏នឹងត្រូវបានមិនអើពើផងដែរ។
- ប្រសិនបើតំបន់មួយត្រូវបានទាំងរាប់បញ្ចូល និងដកចេញ វាត្រូវបានចាត់ទុកថាដកចេញ។

តម្រងតំបន់មានប្រសិទ្ធភាពខ្លាំងសម្រាប់ដំណើរការនៅពេលផ្គូផ្គងជាមួយ navigation region chunks ដែលតម្រឹមនៅលើ grid។
តាមវិធីនេះ តម្រងអាចត្រូវបានកំណត់ឱ្យរាប់បញ្ចូលតែ chunk ទីតាំងចាប់ផ្តើម និង chunks ជុំវិញប៉ុណ្ណោះ ជំនួសឱ្យផែនទីរុករកទាំងមូល។

ទោះបីជាគោលដៅអាចនៅខាងក្រៅ chunks ជុំវិញទាំងនេះក៏ដោយ (តែងតែអាចបន្ថែម "rings" បន្ថែមទៀត) ការរកផ្លូវនឹង
ព្យាយាមបង្កើតផ្លូវទៅកាន់ពហុកោណដែលជិតគោលដៅបំផុត។
ជាធម្មតា វាបង្កើតផ្លូវពាក់កណ្តាលដែលឆ្ពោះទៅទិសដៅទូទៅដែលល្អគ្រប់គ្រាន់
ទាំងអស់នេះសម្រាប់ចំណែកតូចមួយនៃការចំណាយដំណើរការនៃការស្វែងរកផែនទីពេញលេញ។

ការបន្ថែមខាងក្រោមទៅក្នុងស្គ្រីបសំណួររកផ្លូវមូលដ្ឋានបង្ហាញពីគំនិតនៃរបៀបបញ្ចូលការផ្គូផ្គង region chunk ជាមួយតម្រងតំបន់។
នេះមិនមែនជាឧទាហរណ៍ពេញលេញដែលដំណើរការនោះទេ។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    # ...

    var chunk_id_to_region_rid: Dictionary[Vector2i, RID] = {}

    func query_path(p_start_position: Vector2, p_target_position: Vector2, p_navigation_layers: int = 1) -> PackedVector2Array:

        # ...

        var regions_around_start_position: Array[RID] = []

        var chunk_rings: int = 1 # Increase for very small regions or more quality.
        var start_chunk_id: Vector2i = floor(p_start_position / float(chunk_size))

        for y: int in range(start_chunk_id.y - chunk_rings, start_chunk_id.y + chunk_rings):
            for x: int in range(start_chunk_id.x - chunk_rings, start_chunk_id.x + chunk_rings):
                var chunk_id: Vector2i = Vector2i(x, y)
                if chunk_id_to_region_rid.has(chunk_id):
                    var region: RID = chunk_id_to_region_rid[chunk_id]
                    regions_around_start_position.push_back(region)

        query_parameters.included_regions = regions_around_start_position

        # ...

 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    # ...

    var chunk_id_to_region_rid: Dictionary[Vector3i, RID] = {}

    func query_path(p_start_position: Vector3, p_target_position: Vector3, p_navigation_layers: int = 1) -> PackedVector3Array:

        # ...

        var regions_around_start_position: Array[RID] = []

        var chunk_rings: int = 1 # Increase for very small regions or more quality.
        var start_chunk_id: Vector3i = floor(p_start_position / float(chunk_size))
        var y: int = 0 # Assume a planar navigation map for simplicity.

        for z: int in range(start_chunk_id.z - chunk_rings, start_chunk_id.z + chunk_rings):
            for x: int in range(start_chunk_id.x - chunk_rings, start_chunk_id.x + chunk_rings):
                var chunk_id: Vector3i = Vector3i(x, y, z)
                if chunk_id_to_region_rid.has(chunk_id):
                    var region: RID = chunk_id_to_region_rid[chunk_id]
                    regions_around_start_position.push_back(region)

        query_parameters.included_regions = regions_around_start_position

        # ...

ការកាត់តម្រឹមផ្លូវ និងដែនកំណត់
------------------------------

.. tip::

    ដែនកំណត់ដែលបានកំណត់ដោយសមហេតុផលអាចជួយយ៉ាងខ្លាំងដល់ដំណើរការនៅលើផែនទីរុករកធំៗ ជាពិសេសនៅពេលដែលគោលដៅមិនអាចទៅដល់បាន។

.. figure:: img/path_clip_and_limits.gif
   :align: center
   :alt: ការកាត់ផ្លូវដែលត្រឡប់ទៅតាមចម្ងាយជាក់លាក់

   ការកាត់ផ្លូវដែលត្រឡប់ទៅតាមចម្ងាយជាក់លាក់។

ប៉ារ៉ាម៉ែត្រសំណួរអនុញ្ញាតឱ្យកាត់ផ្លូវដែលត្រឡប់ទៅតាមប្រវែងជាក់លាក់។
ជម្រើសទាំងនេះកាត់ផ្លូវជាផ្នែកមួយនៃការដំណើរការបន្ទាប់។ ផ្លូវនៅតែត្រូវបានស្វែងរកដូចជាមានប្រវែងពេញ
ដូច្នេះវានឹងមានគុណភាពដូចគ្នា។
ការកាត់ប្រវែងផ្លូវអាចមានប្រយោជន៍ក្នុងការបង្កើតផ្លូវដែលសមស្របជាងមុនទៅនឹងការលេងហ្គេមដែលមានកម្រិត ឧទាហរណ៍ ហ្គេមយុទ្ធសាស្ត្រដែលមានចម្ងាយចលនាមានកំណត់។

- លក្ខណៈសម្បត្តិ ``path_return_max_length`` អាចត្រូវបានប្រើដើម្បីកាត់ផ្លូវដែលត្រឡប់ទៅតាមប្រវែងអតិបរមាជាក់លាក់។
- លក្ខណៈសម្បត្តិ ``path_return_max_radius`` អាចត្រូវបានប្រើដើម្បីកាត់ផ្លូវដែលត្រឡប់នៅខាងក្នុងកាំរង្វង់ (2D) ឬស្វ៊ែរ (3D) ជុំវិញទីតាំងចាប់ផ្តើម។

ប៉ារ៉ាម៉ែត្រសំណួរអនុញ្ញាតឱ្យកម្រិតការស្វែងរកផ្លូវឱ្យស្វែងរកតែត្រឹមចម្ងាយជាក់លាក់ ឬចំនួនពហុកោណដែលបានស្វែងរកជាក់លាក់ប៉ុណ្ណោះ។
ជម្រើសទាំងនេះគឺសម្រាប់ដំណើរការ ហើយប៉ះពាល់ដល់ការស្វែងរកផ្លូវដោយផ្ទាល់។

- លក្ខណៈសម្បត្តិ ``path_search_max_distance`` អាចត្រូវបានប្រើដើម្បីបញ្ឈប់ការស្វែងរកផ្លូវនៅពេលហួសចម្ងាយនេះពីទីតាំងចាប់ផ្តើម។
- លក្ខណៈសម្បត្តិ ``path_search_max_polygons`` អាចត្រូវបានប្រើដើម្បីបញ្ឈប់ការស្វែងរកផ្លូវនៅពេលហួសចំនួនពហុកោណដែលបានស្វែងរកនេះ។

នៅពេលដែលការស្វែងរកផ្លូវត្រូវបានបញ្ឈប់ដោយសារដល់ដែនកំណត់ ផ្លូវនឹងកំណត់ឡើងវិញ ហើយបង្កើតផ្លូវពីពហុកោណទីតាំងចាប់ផ្តើម
ទៅកាន់ពហុកោណដែលរកឃើញរហូតមកដល់ពេលនេះដែលជិតទីតាំងគោលដៅបំផុត។

.. warning::

    ខណៈពេលដែលល្អសម្រាប់ដំណើរការ ប្រសិនបើតម្លៃដែនកំណត់ការស្វែងរកផ្លូវត្រូវបានកំណត់ទាបពេក ពួកវាអាចប៉ះពាល់ដល់គុណភាពផ្លូវយ៉ាងអវិជ្ជមានខ្លាំង។
    អាស្រ័យលើប្លង់ពហុកោណ និងលំនាំស្វែងរក ផ្លូវដែលត្រឡប់មកវិញអាចទៅក្នុងទិសដៅខុសទាំងស្រុងជំនួសឱ្យទិសដៅនៃគោលដៅ។
