.. _doc_logic_preferences:

ចំណូលចិត្តផ្នែក Logic (Logic preferences)
=========================================

តើអ្នកធ្លាប់ឆ្ងល់ទេថា គួរដោះស្រាយបញ្ហា X ដោយប្រើយុទ្ធសាស្ត្រ Y ឬ Z? អត្ថបទនេះគ្របដណ្តប់លើប្រធានបទជាច្រើនដែលទាក់ទងនឹងភាពស្រពិចស្រពិលទាំងនេះ។

ការបន្ថែម Node និងការផ្លាស់ប្តូរ Property៖ មួយណាធ្វើមុន?
---------------------------------------------------------

នៅពេលចាប់ផ្តើម node ពី script នៅពេល runtime អ្នកអាចនឹងត្រូវផ្លាស់ប្តូរ property ដូចជាឈ្មោះ ឬទីតាំងរបស់ node។ ចម្ងល់ទូទៅមួយគឺ តើអ្នកគួរផ្លាស់ប្តូរតម្លៃទាំងនោះនៅពេលណា?

ការអនុវត្តល្អបំផុតគឺត្រូវផ្លាស់ប្តូរតម្លៃនៅលើ node មុនពេលបន្ថែមវាទៅក្នុង scene tree។ Setter របស់ property មួយចំនួនមានកូដដើម្បីធ្វើបច្ចុប្បន្នភាពតម្លៃពាក់ព័ន្ធផ្សេងទៀត ហើយកូដនោះអាចដំណើរការយឺត! សម្រាប់ករណីភាគច្រើន កូដនេះមិនមានផលប៉ះពាល់ដល់ដំណើរការហ្គេមរបស់អ្នកទេ ប៉ុន្តែក្នុងករណីប្រើប្រាស់ធ្ងន់ធ្ងរដូចជា procedural generation វាអាចធ្វើឱ្យហ្គេមរបស់អ្នកដំណើរការយឺតខ្លាំង។

ដោយសារហេតុផលទាំងនេះ ជាធម្មតាការអនុវត្តល្អបំផុតគឺត្រូវកំណត់តម្លៃដំបូងនៃ node មុនពេលបន្ថែមវាទៅក្នុង scene tree។ មានករណីលើកលែងខ្លះដែលតម្លៃ *មិនអាច* កំណត់មុនពេលបន្ថែមទៅក្នុង scene tree បានទេ ដូចជាការកំណត់ global position ជាដើម។

ការ Load ធៀបនឹងការ Preload
--------------------------

នៅក្នុង GDScript មាន global method :ref:`preload <class_@GDScript_method_preload>`។ វាផ្ទុក resource ឱ្យបានលឿនតាមដែលអាចធ្វើទៅបាន ដើម្បីរៀបចំប្រតិបត្តិការ "loading" ជាមុន និងជៀសវាងការផ្ទុក resource ខណៈពេលកំពុងស្ថិតនៅកណ្តាលកូដដែលរសើបនឹងដំណើរការ (performance-sensitive code)។

គូប្រជែងរបស់វាគឺ method :ref:`load <class_@GDScript_method_load>` ដែលផ្ទុក resource លុះត្រាតែវាទៅដល់ឃ្លា load ប៉ុណ្ណោះ។ នោះគឺ វានឹងផ្ទុក resource នៅនឹងកន្លែង ដែលអាចបង្កឱ្យមានភាពយឺតយ៉ាវនៅពេលវាកើតឡើងនៅកណ្តាលដំណើរការសំខាន់ៗ។ អនុគមន៍ ``load()`` ក៏ជាឈ្មោះកាត់សម្រាប់ :ref:`ResourceLoader.load(path) <class_ResourceLoader_method_load>` ដែលអាចប្រើប្រាស់បានសម្រាប់ភាសា scripting *ទាំងអស់* ផងដែរ។

ដូច្នេះ តើការ preloading កើតឡើងនៅពេលណាធៀបនឹងការ loading ហើយតើអ្នកគួរប្រើមួយណានៅពេលណា? ចូរមើលឧទាហរណ៍មួយ៖

.. tabs::
  .. code-tab:: gdscript GDScript

    # my_buildings.gd
    extends Node

    # Note how constant scripts/scenes have a different naming scheme than
    # their property variants.

    # This value is a constant, so it spawns when the Script object loads.
    # The script is preloading the value. The advantage here is that the editor
    # can offer autocompletion since it must be a static path.
    const BuildingScn = preload("res://building.tscn")

    # 1. The script preloads the value, so it will load as a dependency
    #    of the 'my_buildings.gd' script file. But, because this is a
    #    property rather than a constant, the object won't copy the preloaded
    #    PackedScene resource into the property until the script instantiates
    #    with .new().
    #
    # 2. The preloaded value is inaccessible from the Script object alone. As
    #    such, preloading the value here actually does not provide any benefit.
    #
    # 3. Because the user exports the value, if this script stored on
    #    a node in a scene file, the scene instantiation code will overwrite the
    #    preloaded initial value anyway (wasting it). It's usually better to
    #    provide `null`, empty, or otherwise invalid default values for exports.
    #
    # 4. Instantiating the script on its own with .new() triggers
    #    `load("office.tscn")`, ignoring any value set through the export.
    @export var a_building : PackedScene = preload("office.tscn")

    # Uh oh! This results in an error!
    # One must assign constant values to constants. Because `load` performs a
    # runtime lookup by its very nature, one cannot use it to initialize a
    # constant.
    const OfficeScn = load("res://office.tscn")

    # Successfully loads and only when one instantiates the script! Yay!
    var office_scn = load("res://office.tscn")

  .. code-tab:: csharp

    using Godot;

    // C# and other languages have no concept of "preloading".
    public partial class MyBuildings : Node
    {
        //This is a read-only field, it can only be assigned when it's declared or during a constructor.
        public readonly PackedScene Building = ResourceLoader.Load<PackedScene>("res://building.tscn");

        public PackedScene ABuilding;

        public override void _Ready()
        {
            // Can assign the value during initialization.
            ABuilding = GD.Load<PackedScene>("res://Office.tscn");
        }
    }

  .. code-tab:: cpp C++

    using namespace godot;

    class MyBuildings : public Node {
        GDCLASS(MyBuildings, Node)

    public:
        const Ref<PackedScene> building = ResourceLoader::get_singleton()->load("res://building.tscn");
        Ref<PackedScene> a_building;

        virtual void _ready() override {
            // Can assign the value during initialization.
            a_building = ResourceLoader::get_singleton()->load("res://office.tscn");
        }
    };

ការ Preload អនុញ្ញាតឱ្យ script ដោះស្រាយការផ្ទុកទាំងអស់ភ្លាមៗនៅពេលដែលអ្នកផ្ទុក script។ ការ Preload មានប្រយោជន៍ ប៉ុន្តែក៏មានពេលខ្លះដែលអ្នកមិនចង់ប្រើវាដែរ។ ខាងក្រោមនេះជាចំណុចពិចារណាមួយចំនួននៅពេលកំណត់ថាតើត្រូវប្រើមួយណា៖

1. ប្រសិនបើអ្នកមិនអាចកំណត់ពេលវេលាដែល script អាចនឹងផ្ទុកបានទេ នោះការ preload resource (ជាពិសេស scene ឬ script) អាចបណ្តាលឱ្យមានការផ្ទុកបន្ថែមដែលអ្នកមិនរំពឹងទុក។ នេះអាចនាំឱ្យមានរយៈពេលផ្ទុកដែលប្រែប្រួល និងដោយអចេតនាបន្ថែមលើប្រតិបត្តិការផ្ទុកដើមរបស់ script។

2. ប្រសិនបើអ្វីផ្សេងទៀតអាចជំនួសតម្លៃបាន (ដូចជាការចាប់ផ្តើម exported របស់ scene) នោះការ preload តម្លៃមិនមានន័យអ្វីឡើយ។ ចំណុចនេះមិនមែនជាកត្តាសំខាន់ទេ ប្រសិនបើអ្នកមានបំណងបង្កើត script ដោយខ្លួនឯងជានិច្ច។

3. ប្រសិនបើអ្នកគ្រាន់តែចង់ 'នាំចូល' class resource ផ្សេងទៀត (script ឬ scene) នោះការប្រើថេរដែលបាន preload ជារឿយៗជាវិធីសាស្ត្រល្អបំផុត។ ទោះជាយ៉ាងណាក៏ដោយ ក្នុងករណីពិសេស អ្នកប្រហែលជាមិនចង់ធ្វើបែបនេះទេ៖

   1. ប្រសិនបើ class ដែលបាន 'នាំចូល' ងាយនឹងផ្លាស់ប្តូរ នោះវាគួរតែជា property ជំនួសវិញ ដែលត្រូវបានចាប់ផ្តើមដោយប្រើ ``@export`` ឬ ``load()`` (ហើយប្រហែលជាមិនចាំបាច់ចាប់ផ្តើមរហូតដល់ពេលក្រោយក៏បាន)។

   2. ប្រសិនបើ script ត្រូវការ dependencies ច្រើនពេក ហើយអ្នកមិនចង់ប្រើប្រាស់អង្គចងចាំច្រើនពេកទេ នោះអ្នកអាចនឹងចង់ផ្ទុក និងដកចេញ (load និង unload) dependencies ផ្សេងៗនៅពេល runtime នៅពេលស្ថានភាពផ្លាស់ប្តូរ។ ប្រសិនបើអ្នក preload resources ទៅក្នុងថេរ នោះវិធីតែមួយគត់ដើម្បីដក resource ទាំងនេះចេញគឺត្រូវដក script ទាំងមូលចេញ។ ផ្ទុយទៅវិញ ប្រសិនបើពួកវាត្រូវបានផ្ទុកជា properties នោះអ្នកអាចកំណត់ properties ទាំងនេះទៅជា ``null`` ហើយលុប references ទាំងអស់ទៅកាន់ resource នោះ (ដែលជាប្រភេទ extend ពី :ref:`RefCounted <class_RefCounted>` នឹងធ្វើឱ្យ resources លុបខ្លួនឯងចេញពីអង្គចងចាំ)។

Level ធំៗ៖ Static ធៀបនឹង Dynamic
--------------------------------

ប្រសិនបើអ្នកកំពុងបង្កើត level ធំមួយ តើស្ថានភាពណាដែលសមស្របបំផុត? តើគួរតែបង្កើត level ជាកន្លែង static តែមួយមែនទេ? ឬគួរតែផ្ទុក level ជាបំណែកៗ ហើយផ្លាស់ប្តូរមាតិកាពិភពហ្គេមតាមតម្រូវការ?

ចម្លើយសាមញ្ញគឺ "នៅពេលដែលដំណើរការ (performance) ទាមទារវា"។ ភាពស្រពិចស្រពិលដែលទាក់ទងនឹងជម្រើសទាំងពីរគឺជាជម្រើសសរសេរកម្មវិធីដ៏ចំណាស់មួយ៖ តើអ្នកបង្កើនប្រសិទ្ធភាពអង្គចងចាំ (memory) លើសល្បឿន (speed) ឬផ្ទុយមកវិញ?

ចម្លើយសាមញ្ញបំផុតគឺប្រើ static level ដែលផ្ទុកអ្វីៗគ្រប់យ៉ាងក្នុងពេលតែមួយ។ ប៉ុន្តែ អាស្រ័យលើគម្រោង វិធីនេះអាចប្រើប្រាស់អង្គចងចាំយ៉ាងច្រើន។ ការខ្ជះខ្ជាយ RAM របស់អ្នកប្រើប្រាស់នាំឱ្យកម្មវិធីដំណើរការយឺត ឬគាំងទាំងស្រុងដោយសារអ្វីៗផ្សេងទៀតដែលកុំព្យូទ័រព្យាយាមធ្វើក្នុងពេលតែមួយ។

មិនថាមានរឿងអ្វីកើតឡើងទេ អ្នកគួរតែបំបែក scene ធំៗទៅជា scene តូចៗ (ដើម្បីជួយក្នុងការប្រើប្រាស់ assets ឡើងវិញ)។ បន្ទាប់មក អ្នកអភិវឌ្ឍន៍អាចរចនា node ដែលគ្រប់គ្រងការបង្កើត/ផ្ទុក និងការលុប/ដកចេញនូវ resources និង nodes ក្នុងពេលវេលាជាក់ស្តែង។ ហ្គេមដែលមានបរិយាកាសធំ និងសម្បូរបែប ឬធាតុដែលបង្កើតដោយស្វ័យប្រវត្តិ (procedurally generated) ច្រើនតែអនុវត្តយុទ្ធសាស្ត្រទាំងនេះដើម្បីជៀសវាងការខ្ជះខ្ជាយអង្គចងចាំ។

ម៉្យាងវិញទៀត ការសរសេរកូដប្រព័ន្ធ dynamic គឺស្មុគស្មាញជាង។ វាប្រើ logic ដែលសរសេរកម្មវិធីច្រើនជាងមុន ដែលបង្កើតឱកាសឱ្យមាន error និង bug។ ប្រសិនបើអ្នកមិនប្រុងប្រយ័ត្នទេ អ្នកអាចបង្កើតប្រព័ន្ធមួយដែលធ្វើឱ្យបំណុលបច្ចេកទេស (technical debt) នៃកម្មវិធីកើនឡើង។

ដូច្នេះ ជម្រើសល្អបំផុតគឺ...

1. ប្រើ static levels សម្រាប់ហ្គេមតូចៗ។

2. ប្រសិនបើអ្នកមានពេលវេលា/ធនធានលើហ្គេមមធ្យម/ធំ សូមបង្កើតបណ្ណាល័យ ឬ plugin ដែលអាចគ្រប់គ្រង node និង resource ដោយប្រើកូដ។ ប្រសិនបើត្រូវបានកែលម្អជាបន្តបន្ទាប់ដើម្បីបង្កើនភាពងាយស្រួលប្រើប្រាស់ និងស្ថិរភាព នោះវាអាចវិវត្តទៅជាឧបករណ៍ដែលអាចទុកចិត្តបាននៅទូទាំងគម្រោង។

3. ប្រើ dynamic logic សម្រាប់ហ្គេមមធ្យម/ធំ ពីព្រោះអ្នកមានជំនាញសរសេរកូដ ប៉ុន្តែគ្មានពេលវេលា ឬធនធានដើម្បីកែលម្អកូដឱ្យល្អឥតខ្ចោះ (ហ្គេមត្រូវតែបញ្ចប់ឱ្យទាន់)។ អាច refactor នៅពេលក្រោយដើម្បីបំបែកកូដទៅជា plugin បាន។

សម្រាប់ឧទាហរណ៍នៃវិធីផ្សេងៗដែលអ្នកអាចផ្លាស់ប្តូរ scene នៅពេល runtime សូមមើលឯកសារ :ref:`"ផ្លាស់ប្តូរ scene ដោយដៃ" <doc_change_scenes_manually>`។
