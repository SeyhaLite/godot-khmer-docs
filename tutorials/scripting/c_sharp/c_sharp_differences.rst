.. _doc_c_sharp_differences:

ភាពខុសគ្នានៃ C# API ធៀបនឹង GDScript
====================================

នេះគឺជាបញ្ជី (មិនទាន់ពេញលេញ) នៃភាពខុសគ្នានៃ API រវាង C# និង GDScript។

ភាពខុសគ្នាទូទៅ
--------------

ដូចបានពន្យល់នៅក្នុង :ref:`doc_c_sharp_general_differences` ``PascalCase`` ត្រូវបានប្រើ
ដើម្បីចូលប្រើ Godot APIs នៅក្នុង C# ជំនួសឱ្យ ``snake_case`` ដែលប្រើដោយ GDScript និង
C++។ នៅកន្លែងដែលអាចធ្វើទៅបាន fields និង getters/setters ត្រូវបានបម្លែងទៅជា
properties។ ជាទូទៅ C# Godot API ខិតខំធ្វើឱ្យមានលក្ខណៈស្តង់ដារតាមភាសា (idiomatic) តាមដែលអាច
ធ្វើទៅបាន។ សូមមើល :ref:`doc_c_sharp_styleguide` ដែលយើងលើកទឹកចិត្ត
ឱ្យអ្នកប្រើសម្រាប់កូដ C# ផ្ទាល់ខ្លួនរបស់អ្នកផងដែរ។

នៅក្នុង GDScript setters/getters នៃ property អាចត្រូវបានហៅដោយផ្ទាល់ ទោះបីជា
វាមិនត្រូវបានលើកទឹកចិត្តក៏ដោយ។ នៅក្នុង C# មានតែ property ប៉ុណ្ណោះដែលត្រូវបានកំណត់។ ឧទាហរណ៍ ដើម្បី
បម្លែងកូដ GDScript ``x.set_name("Friend")`` ទៅជា C# សូមសរសេរ
``x.Name = "Friend";``។

C# IDE នឹងផ្តល់នូវ intellisense ដែលមានប្រយោជន៍បំផុតនៅពេលស្វែងរក
C# APIs ដែលបានប្តូរឈ្មោះ។ កម្មវិធីកែសម្រួលស្គ្រីបដែលភ្ជាប់មកជាមួយ Godot មិនមានការគាំទ្រសម្រាប់ C#
intellisense ទេ ហើយវាក៏មិនផ្តល់នូវឧបករណ៍អភិវឌ្ឍន៍ C# ជាច្រើនទៀតដែល
ត្រូវបានចាត់ទុកថាចាំបាច់នោះដែរ។ សូមមើល :ref:`doc_c_sharp_setup_external_editor`។

វិសាលភាពសកល (Global scope)
---------------------------

អនុគមន៍សកល និង constants មួយចំនួនត្រូវតែផ្លាស់ទីទៅកាន់ថ្នាក់ (classes) ដោយសារ C#
មិនអនុញ្ញាតឱ្យប្រកាសពួកវានៅក្នុង namespaces ទេ។
Global constants ភាគច្រើនត្រូវបានផ្លាស់ទីទៅកាន់ enums ផ្ទាល់ខ្លួនរបស់ពួកវា។

Constants
~~~~~~~~~

នៅក្នុង C# មានតែ primitive types ប៉ុណ្ណោះដែលអាចជា constant បាន។ ឧទាហរណ៍ constant ``TAU``
ត្រូវបានជំនួសដោយ constant ``Mathf.Tau`` ប៉ុន្តែ constant ``Vector2.RIGHT``
ត្រូវបានជំនួសដោយ read-only property ``Vector2.Right``។ វាមានឥរិយាបថស្រដៀងគ្នា
ទៅនឹង constant ប៉ុន្តែមិនអាចប្រើនៅក្នុងបរិបទមួយចំនួនដូចជាឃ្លា ``switch`` បានទេ។

Global enum constants ត្រូវបានផ្លាស់ទីទៅកាន់ enums ផ្ទាល់ខ្លួនរបស់ពួកវា។
ឧទាហរណ៍ constants ``ERR_*`` ត្រូវបានផ្លាស់ទីទៅកាន់ enum ``Error``។

ករណីពិសេស៖

=======================  ===========================================================
GDScript                 C#
=======================  ===========================================================
``TYPE_*``               enum ``Variant.Type``
``OP_*``                 enum ``Variant.Operator``
=======================  ===========================================================

អនុគមន៍គណិតវិទ្យា (Math functions)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អនុគមន៍គណិតវិទ្យាសកល ដូចជា ``abs``, ``acos``, ``asin``, ``atan`` និង ``atan2`` មានទីតាំង
នៅក្រោម ``Mathf`` ជា ``Abs``, ``Acos``, ``Asin``, ``Atan`` និង ``Atan2``។
constant ``PI`` អាចត្រូវបានរកឃើញជា ``Mathf.Pi``។

C# ក៏ផ្តល់នូវថ្នាក់ static `System.Math`_ និង `System.MathF`_ ដែលអាច
មានប្រតិបត្តិការគណិតវិទ្យាមានប្រយោជន៍ផ្សេងទៀត។

.. _System.Math: https://learn.microsoft.com/en-us/dotnet/api/system.math
.. _System.MathF: https://learn.microsoft.com/en-us/dotnet/api/system.mathf

អនុគមន៍ចៃដន្យ (Random functions)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អនុគមន៍ចៃដន្យសកល ដូចជា ``rand_range`` និង ``rand_seed`` មានទីតាំងនៅក្រោម ``GD``។
ឧទាហរណ៍៖ ``GD.RandRange`` និង ``GD.RandSeed``។

សូមពិចារណាប្រើ `System.Random`_ ឬ ប្រសិនបើអ្នកត្រូវការភាពចៃដន្យដែលរឹងមាំផ្នែកគ្រីបតូក្រាហ្វី
`System.Security.Cryptography.RandomNumberGenerator`_។

.. _System.Random: https://learn.microsoft.com/en-us/dotnet/api/system.random
.. _System.Security.Cryptography.RandomNumberGenerator: https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.randomnumbergenerator

អនុគមន៍ផ្សេងទៀត (Other functions)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អនុគមន៍សកលជាច្រើនទៀតដូចជា ``print`` និង ``var_to_str`` មានទីតាំងនៅក្រោម ``GD``។
ឧទាហរណ៍៖ ``GD.Print`` និង ``GD.VarToStr``។

ករណីលើកលែង៖

============================  =======================================================
GDScript                      C#
============================  =======================================================
``weakref(obj)``              ``GodotObject.WeakRef(obj)``
``instance_from_id(id)``      ``GodotObject.InstanceFromId(id)``
``is_instance_id_valid(id)``  ``GodotObject.IsInstanceIdValid(id)``
``is_instance_valid(obj)``    ``GodotObject.IsInstanceValid(obj)``
============================  =======================================================

គន្លឹះ (Tips)
~~~~~~~~~~~~~

ពេលខ្លះវាអាចមានប្រយោជន៍ក្នុងការប្រើ directive ``using static``។ directive នេះអនុញ្ញាត
ឱ្យចូលប្រើសមាជិក និង nested types នៃថ្នាក់មួយដោយមិនចាំបាច់បញ្ជាក់ឈ្មោះថ្នាក់។

ឧទាហរណ៍៖

.. code-block:: csharp

    using static Godot.GD;

    public class Test
    {
        static Test()
        {
            Print("Hello"); // Instead of GD.Print("Hello");
        }
    }

បញ្ជីពេញលេញនៃភាពសមមូល (Full list of equivalences)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

បញ្ជីនៃអនុគមន៍វិសាលភាពសកលរបស់ Godot និងសមមូលរបស់ពួកវានៅក្នុង C#៖

===============================  ==============================================================
GDScript                         C#
===============================  ==============================================================
abs                              Mathf.Abs
absf                             Mathf.Abs
absi                             Mathf.Abs
acos                             Mathf.Acos
acosh                            Mathf.Acosh
angle_difference                 Mathf.AngleDifference
asin                             Mathf.Asin
asinh                            Mathf.Asinh
atan                             Mathf.Atan
atan2                            Mathf.Atan2
atanh                            Mathf.Atanh
bezier_derivative                Mathf.BezierDerivative
bezier_interpolate               Mathf.BezierInterpolate
bytes_to_var                     GD.BytesToVar
bytes_to_var_with_objects        GD.BytesToVarWithObjects
ceil                             Mathf.Ceil
ceilf                            Mathf.Ceil
ceili                            Mathf.CeilToInt
clamp                            Mathf.Clamp
clampf                           Mathf.Clamp
clampi                           Mathf.Clamp
cos                              Mathf.Cos
cosh                             Mathf.Cosh
cubic_interpolate                Mathf.CubicInterpolate
cubic_interpolate_angle          Mathf.CubicInterpolateAngle
cubic_interpolate_angle_in_time  Mathf.CubicInterpolateInTime
cubic_interpolate_in_time        Mathf.CubicInterpolateAngleInTime
db_to_linear                     Mathf.DbToLinear
deg_to_rad                       Mathf.DegToRad
ease                             Mathf.Ease
error_string                     Error.ToString
exp                              Mathf.Exp
floor                            Mathf.Floor
floorf                           Mathf.Floor
floori                           Mathf.FloorToInt
fmod                             operator %
fposmod                          Mathf.PosMod
hash                             GD.Hash
instance_from_id                 GodotObject.InstanceFromId
inverse_lerp                     Mathf.InverseLerp
is_equal_approx                  Mathf.IsEqualApprox
is_finite                        Mathf.IsFinite ឬ `float.IsFinite`_ ឬ `double.IsFinite`_
is_inf                           Mathf.IsInf ឬ `float.IsInfinity`_ ឬ `double.IsInfinity`_
is_instance_id_valid             GodotObject.IsInstanceIdValid
is_instance_valid                GodotObject.IsInstanceValid
is_nan                           Mathf.IsNaN ឬ `float.IsNaN`_ ឬ `double.IsNaN`_
is_same                          operator == ឬ `object.ReferenceEquals`_
is_zero_approx                   Mathf.IsZeroApprox
lerp                             Mathf.Lerp
lerp_angle                       Mathf.LerpAngle
lerpf                            Mathf.Lerp
linear_to_db                     Mathf.LinearToDb
log                              Mathf.Log
max                              Mathf.Max
maxf                             Mathf.Max
maxi                             Mathf.Max
min                              Mathf.Min
minf                             Mathf.Min
mini                             Mathf.Min
move_toward                      Mathf.MoveToward
nearest_po2                      Mathf.NearestPo2
pingpong                         Mathf.PingPong
posmod                           Mathf.PosMod
pow                              Mathf.Pow
print                            GD.Print
print_rich                       GD.PrintRich
print_verbose                    ប្រើ OS.IsStdoutVerbose និង GD.Print
printerr                         GD.PrintErr
printraw                         GD.PrintRaw
prints                           GD.PrintS
printt                           GD.PrintT
push_error                       GD.PushError
push_warning                     GD.PushWarning
rad_to_deg                       Mathf.RadToDeg
rand_from_seed                   GD.RandFromSeed
randf                            GD.Randf
randf_range                      GD.RandRange
randfn                           GD.Randfn
randi                            GD.Randi
randi_range                      GD.RandRange
randomize                        GD.Randomize
remap                            Mathf.Remap
rid_allocate_id                  N/A
rid_from_int64                   N/A
rotate_toward                    Mathf.RotateToward
round                            Mathf.Round
roundf                           Mathf.Round
roundi                           Mathf.RoundToInt
seed                             GD.Seed
sign                             Mathf.Sign
signf                            Mathf.Sign
signi                            Mathf.Sign
sin                              Mathf.Sin
sinh                             Mathf.Sinh
smoothstep                       Mathf.SmoothStep
snapped                          Mathf.Snapped
snappedf                         Mathf.Snapped
snappedi                         Mathf.Snapped
sqrt                             Mathf.Sqrt
step_decimals                    Mathf.StepDecimals
str                              ប្រើ `$ string interpolation`_
str_to_var                       GD.StrToVar
tan                              Mathf.Tan
tanh                             Mathf.Tanh
type_convert                     Variant.As<T> ឬ GD.Convert
type_string                      Variant.Type.ToString
typeof                           Variant.VariantType
var_to_bytes                     GD.VarToBytes
var_to_bytes_with_objects        GD.VarToBytesWithObjects
var_to_str                       GD.VarToStr
weakref                          GodotObject.WeakRef
wrap                             Mathf.Wrap
wrapf                            Mathf.Wrap
wrapi                            Mathf.Wrap
===============================  ==============================================================

.. _$ string interpolation: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated
.. _double.IsFinite: https://learn.microsoft.com/en-us/dotnet/api/system.double.isfinite
.. _double.IsInfinity: https://learn.microsoft.com/en-us/dotnet/api/system.double.isinfinity
.. _double.IsNaN: https://learn.microsoft.com/en-us/dotnet/api/system.double.isnan
.. _float.IsFinite: https://learn.microsoft.com/en-us/dotnet/api/system.single.isfinite
.. _float.IsInfinity: https://learn.microsoft.com/en-us/dotnet/api/system.single.isinfinity
.. _float.IsNaN: https://learn.microsoft.com/en-us/dotnet/api/system.single.isnan
.. _object.ReferenceEquals: https://learn.microsoft.com/en-us/dotnet/api/system.object.referenceequals

បញ្ជីនៃអនុគមន៍ឧបករណ៍ប្រើប្រាស់ GDScript និងសមមូលរបស់ពួកវានៅក្នុង C#៖

=======================  ==============================================================
GDScript                 C#
=======================  ==============================================================
assert                   `System.Diagnostics.Debug.Assert`_
char                     ប្រើការបម្លែងដោយផ្ទាល់៖ ``(char)65``
convert                  GD.Convert
dict_to_inst             N/A
get_stack                `System.Environment.StackTrace`_
inst_to_dict             N/A
len                      N/A
load                     GD.Load
preload                  N/A
print_debug              N/A
print_stack              GD.Print(`System.Environment.StackTrace`_)
range                    GD.Range ឬ `System.Linq.Enumerable.Range`_
type_exists              ClassDB.ClassExists(type)
=======================  ==============================================================

.. _System.Diagnostics.Debug.Assert: https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.debug.assert
.. _System.Environment.StackTrace: https://learn.microsoft.com/en-us/dotnet/api/system.environment.stacktrace
.. _System.Linq.Enumerable.Range: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.range

``preload`` ដូចដែលវាដំណើរការនៅក្នុង GDScript មិនមាននៅក្នុង C# ទេ។
ប្រើ ``GD.Load`` ឬ ``ResourceLoader.Load`` ជំនួសវិញ។

ចំណាំ ``@export`` (``@export`` annotation)
-------------------------------------------

ប្រើ attribute ``[Export]`` ជំនួសឱ្យចំណាំ ``@export`` របស់ GDScript។
attribute នេះក៏អាចត្រូវបានផ្តល់ជូនជាមួយប៉ារ៉ាម៉ែត្រស្រេចចិត្ត :ref:`PropertyHint<enum_@GlobalScope_PropertyHint>` និង ``hintString`` ផងដែរ។
តម្លៃលំនាំដើមអាចត្រូវបានកំណត់ដោយការកំណត់តម្លៃ។

ឧទាហរណ៍៖

.. code-block:: csharp

    using Godot;

    public partial class MyNode : Node
    {
        [Export]
        private NodePath _nodePath;

        [Export]
        private string _name = "default";

        [Export(PropertyHint.Range, "0,100000,1000,or_greater")]
        private int _income;

        [Export(PropertyHint.File, "*.png,*.jpg")]
        private string _icon;
    }

សូមមើលផងដែរ៖ :ref:`doc_c_sharp_exports`។

ពាក្យគន្លឹះ ``signal`` (``signal`` keyword)
-------------------------------------------

ប្រើ attribute ``[Signal]`` ដើម្បីប្រកាស signal ជំនួសឱ្យពាក្យគន្លឹះ ``signal`` របស់ GDScript។
attribute នេះគួរតែត្រូវបានប្រើនៅលើ ``delegate`` ដែលហត្ថលេខាឈ្មោះរបស់វានឹងត្រូវបានប្រើដើម្បីកំណត់ signal។
``delegate`` ត្រូវតែមានបច្ច័យ ``EventHandler`` ហើយ ``event`` មួយនឹងត្រូវបានបង្កើតនៅក្នុងថ្នាក់ដែលមានឈ្មោះដូចគ្នា ប៉ុន្តែគ្មានបច្ច័យ ហើយប្រើឈ្មោះ event នោះជាមួយ ``EmitSignal``។

.. code-block:: csharp

    [Signal]
    delegate void MySignalEventHandler(string willSendAString);

សូមមើលផងដែរ៖ :ref:`doc_c_sharp_signals`។

ចំណាំ ``@onready`` (``@onready`` annotation)
---------------------------------------------

GDScript មានសមត្ថភាពពន្យារពេលការចាប់ផ្តើមអថេរសមាជិករហូតដល់អនុគមន៍ ready
ត្រូវបានហៅជាមួយ :ref:`@onready <doc_gdscript_onready_annotation>`។
ឧទាហរណ៍៖

.. code-block:: gdscript

    @onready var my_label = get_node("MyLabel")

ទោះជាយ៉ាងណាក៏ដោយ C# មិនមានសមត្ថភាពនេះទេ។ ដើម្បីសម្រេចបានលទ្ធផលដូចគ្នា អ្នកត្រូវធ្វើបែបនេះ។

.. code-block:: csharp

    private Label _myLabel;

    public override void _Ready()
    {
        _myLabel = GetNode<Label>("MyLabel");
    }

Singletons
----------

Singletons មានជាថ្នាក់ static ជាជាងការប្រើប្រាស់ singleton pattern។
នេះគឺដើម្បីធ្វើឱ្យកូដខ្លីជាងការប្រើប្រាស់លក្ខណៈសម្បត្តិ ``Instance``។

ឧទាហរណ៍៖

.. code-block:: csharp

    Input.IsActionPressed("ui_down")

ទោះជាយ៉ាងណាក៏ដោយ ក្នុងករណីកម្របំផុតមួយចំនួន នេះមិនគ្រប់គ្រាន់ទេ។ ឧទាហរណ៍ អ្នកប្រហែលជាចង់
ចូលប្រើសមាជិកពីថ្នាក់មូលដ្ឋាន ``GodotObject`` ដូចជា ``Connect``។
សម្រាប់ករណីប្រើប្រាស់បែបនេះ យើងផ្តល់នូវលក្ខណៈសម្បត្តិ static ដែលមានឈ្មោះថា ``Singleton`` ដែលត្រឡប់មកវិញ
នូវ instance របស់ singleton។ ប្រភេទនៃ instance នេះគឺ ``GodotObject``។

ឧទាហរណ៍៖

.. code-block:: csharp

    Input.Singleton.JoyConnectionChanged += Input_JoyConnectionChanged;

ប្រសិនបើអ្នកកំពុងអភិវឌ្ឍ main screen plugins វាចាំបាច់ត្រូវកត់សម្គាល់ថា
``EditorInterface`` មិនមែនជាថ្នាក់ static នៅក្នុង C# ទេ មិនដូចនៅក្នុង GDScript ឡើយ។
ដូច្នេះ អ្នកត្រូវតែប្រើ singleton pattern ដើម្បីទទួលបាន instance នៃ
``EditorInterface``៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``EditorInterface``        ``EditorInterface.Singleton``
====================  ==============================================================

String
------

ប្រើ ``System.String`` (``string``)។ វិធីសាស្ត្រ String ភាគច្រើនរបស់ Godot មាន
សមមូលនៅក្នុង ``System.String`` ឬត្រូវបានផ្តល់ជូនដោយថ្នាក់ ``StringExtensions``
ជា extension methods។

ចំណាំថាខ្សែអក្សរ C# ប្រើការអ៊ិនកូដ UTF-16 ចំណែកឯ Godot Strings ប្រើការអ៊ិនកូដ UTF-32។

ឧទាហរណ៍៖

.. code-block:: csharp

    string text = "Get up!";
    string[] bigrams = text.Bigrams(); // ["Ge", "et", "t ", " u", "up", "p!"]

Strings គឺ immutable នៅក្នុង .NET ដូច្នេះរាល់វិធីសាស្ត្រទាំងអស់ដែលកែប្រែខ្សែអក្សរមិន
កែប្រែខ្សែអក្សរដើមទេ ហើយត្រឡប់មកវិញនូវខ្សែអក្សរដែលទើបបង្កើតថ្មីជាមួយនឹង
ការកែប្រែដែលបានអនុវត្ត។ ដើម្បីជៀសវាងការបង្កើតការបែងចែកអង្គចងចាំខ្សែអក្សរច្រើន សូមពិចារណា
ប្រើប្រាស់ `StringBuilder`_។

បញ្ជីនៃវិធីសាស្ត្រ String របស់ Godot និងសមមូលរបស់ពួកវានៅក្នុង C#៖

=======================  ================================================================================
GDScript                 C#
=======================  ================================================================================
begins_with              `string.StartsWith`_
bigrams                  StringExtensions.Bigrams
bin_to_int               StringExtensions.BinToInt
c_escape                 StringExtensions.CEscape
c_unescape               StringExtensions.CUnescape
capitalize               StringExtensions.Capitalize
casecmp_to               StringExtensions.CasecmpTo ឬ StringExtensions.CompareTo (ពិចារណាប្រើ `string.Equals`_ ឬ `string.Compare`_)
chr                      N/A
contains                 `string.Contains`_
count                    StringExtensions.Count (ពិចារណាប្រើ `RegEx`_)
countn                   StringExtensions.CountN (ពិចារណាប្រើ `RegEx`_)
dedent                   StringExtensions.Dedent
ends_with                `string.EndsWith`_
erase                    `string.Remove`_ (ពិចារណាប្រើ `StringBuilder`_ ដើម្បីកែប្រែខ្សែអក្សរ)
find                     StringExtensions.Find (ពិចារណាប្រើ `string.IndexOf`_ ឬ `string.IndexOfAny`_)
findn                    StringExtensions.FindN (ពិចារណាប្រើ `string.IndexOf`_ ឬ `string.IndexOfAny`_)
format                   ប្រើ `$ string interpolation`_
get_base_dir             StringExtensions.GetBaseDir
get_basename             StringExtensions.GetBaseName
get_extension            StringExtensions.GetExtension
get_file                 StringExtensions.GetFile
get_slice                N/A
get_slice_count          N/A
get_slicec               N/A
hash                     StringExtensions.Hash (ពិចារណាប្រើ `object.GetHashCode`_ លុះត្រាតែអ្នកត្រូវការធានាឥរិយាបថដូចគ្នានឹង GDScript)
hex_decode               StringExtensions.HexDecode (ពិចារណាប្រើ `System.Convert.FromHexString`_)
hex_to_int               StringExtensions.HexToInt (ពិចារណាប្រើ `int.Parse`_ ឬ `long.Parse`_ ជាមួយ `System.Globalization.NumberStyles.HexNumber`_)
humanize_size            N/A
indent                   StringExtensions.Indent
insert                   `string.Insert`_ (ពិចារណាប្រើ `StringBuilder`_ ដើម្បីកែប្រែខ្សែអក្សរ)
is_absolute_path         StringExtensions.IsAbsolutePath
is_empty                 `string.IsNullOrEmpty`_ ឬ `string.IsNullOrWhiteSpace`_
is_relative_path         StringExtensions.IsRelativePath
is_subsequence_of        StringExtensions.IsSubsequenceOf
is_subsequence_ofn       StringExtensions.IsSubsequenceOfN
is_valid_filename        StringExtensions.IsValidFileName
is_valid_float           StringExtensions.IsValidFloat (ពិចារណាប្រើ `float.TryParse`_ ឬ `double.TryParse`_)
is_valid_hex_number      StringExtensions.IsValidHexNumber
is_valid_html_color      StringExtensions.IsValidHtmlColor
is_valid_identifier      StringExtensions.IsValidIdentifier
is_valid_int             StringExtensions.IsValidInt (ពិចារណាប្រើ `int.TryParse`_ ឬ `long.TryParse`_)
is_valid_ip_address      StringExtensions.IsValidIPAddress
join                     `string.Join`_
json_escape              StringExtensions.JSONEscape
left                     StringExtensions.Left (ពិចារណាប្រើ `string.Substring`_ ឬ `string.AsSpan`_)
length                   `string.Length`_
lpad                     `string.PadLeft`_
lstrip                   `string.TrimStart`_
match                    StringExtensions.Match (ពិចារណាប្រើ `RegEx`_)
matchn                   StringExtensions.MatchN (ពិចារណាប្រើ `RegEx`_)
md5_buffer               StringExtensions.Md5Buffer (ពិចារណាប្រើ `System.Security.Cryptography.MD5.HashData`_)
md5_text                 StringExtensions.Md5Text (ពិចារណាប្រើ `System.Security.Cryptography.MD5.HashData`_ ជាមួយ StringExtensions.HexEncode)
naturalnocasecmp_to      N/A (ពិចារណាប្រើ `string.Equals`_ ឬ `string.Compare`_)
nocasecmp_to             StringExtensions.NocasecmpTo ឬ StringExtensions.CompareTo (ពិចារណាប្រើ `string.Equals`_ ឬ `string.Compare`_)
num                      `float.ToString`_ ឬ `double.ToString`_
num_int64                `int.ToString`_ ឬ `long.ToString`_
num_scientific           `float.ToString`_ ឬ `double.ToString`_
num_uint64               `uint.ToString`_ ឬ `ulong.ToString`_
pad_decimals             StringExtensions.PadDecimals
pad_zeros                StringExtensions.PadZeros
path_join                StringExtensions.PathJoin
repeat                   ប្រើ `string constructor`_ ឬ `StringBuilder`_
replace                  `string.Replace`_ ឬ `RegEx`_
replacen                 StringExtensions.ReplaceN (ពិចារណាប្រើ `string.Replace`_ ឬ `RegEx`_)
reverse                  N/A
rfind                    StringExtensions.RFind (ពិចារណាប្រើ `string.LastIndexOf`_ ឬ `string.LastIndexOfAny`_)
rfindn                   StringExtensions.RFindN (ពិចារណាប្រើ `string.LastIndexOf`_ ឬ `string.LastIndexOfAny`_)
right                    StringExtensions.Right (ពិចារណាប្រើ `string.Substring`_ ឬ `string.AsSpan`_)
rpad                     `string.PadRight`_
rsplit                   N/A
rstrip                   `string.TrimEnd`_
sha1_buffer              StringExtensions.Sha1Buffer (ពិចារណាប្រើ `System.Security.Cryptography.SHA1.HashData`_)
sha1_text                StringExtensions.Sha1Text (ពិចារណាប្រើ `System.Security.Cryptography.SHA1.HashData`_ ជាមួយ StringExtensions.HexEncode)
sha256_buffer            StringExtensions.Sha256Buffer (ពិចារណាប្រើ `System.Security.Cryptography.SHA256.HashData`_)
sha256_text              StringExtensions.Sha256Text (ពិចារណាប្រើ `System.Security.Cryptography.SHA256.HashData`_ ជាមួយ StringExtensions.HexEncode)
similarity               StringExtensions.Similarity
simplify_path            StringExtensions.SimplifyPath
split                    StringExtensions.Split (ពិចារណាប្រើ `string.Split`_)
split_floats             StringExtensions.SplitFloat
strip_edges              StringExtensions.StripEdges (ពិចារណាប្រើ `string.Trim`_, `string.TrimStart`_ ឬ `string.TrimEnd`_)
strip_escapes            StringExtensions.StripEscapes
substr                   StringExtensions.Substr (ពិចារណាប្រើ `string.Substring`_ ឬ `string.AsSpan`_)
to_ascii_buffer          StringExtensions.ToAsciiBuffer (ពិចារណាប្រើ `System.Text.Encoding.ASCII.GetBytes`_)
to_camel_case            StringExtensions.ToCamelCase
to_float                 StringExtensions.ToFloat (ពិចារណាប្រើ `float.TryParse`_ ឬ `double.TryParse`_)
to_int                   StringExtensions.ToInt (ពិចារណាប្រើ `int.TryParse`_ ឬ `long.TryParse`_)
to_lower                 `string.ToLower`_
to_pascal_case           StringExtensions.ToPascalCase
to_snake_case            StringExtensions.ToSnakeCase
to_upper                 `string.ToUpper`_
to_utf16_buffer          StringExtensions.ToUtf16Buffer (ពិចារណាប្រើ `System.Text.Encoding.UTF16.GetBytes`_)
to_utf32_buffer          StringExtensions.ToUtf32Buffer (ពិចារណាប្រើ `System.Text.Encoding.UTF32.GetBytes`_)
to_utf8_buffer           StringExtensions.ToUtf8Buffer (ពិចារណាប្រើ `System.Text.Encoding.UTF8.GetBytes`_)
to_wchar_buffer          StringExtensions.ToUtf16Buffer នៅក្នុង Windows និង StringExtensions.ToUtf32Buffer នៅលើវេទិកាផ្សេងទៀត
trim_prefix              StringExtensions.TrimPrefix
trim_suffix              StringExtensions.TrimSuffix
unicode_at               `string[int]`_ indexer
uri_decode               StringExtensions.URIDecode (ពិចារណាប្រើ `System.Uri.UnescapeDataString`_)
uri_encode               StringExtensions.URIEncode (ពិចារណាប្រើ `System.Uri.EscapeDataString`_)
validate_node_name       StringExtensions.ValidateNodeName
xml_escape               StringExtensions.XMLEscape
xml_unescape             StringExtensions.XMLUnescape
=======================  ================================================================================

បញ្ជីនៃវិធីសាស្ត្រ PackedByteArray របស់ Godot ដែលបង្កើត String និងសមមូលរបស់ពួកវានៅក្នុង C#៖

=========================  ================================================================================
GDScript                   C#
=========================  ================================================================================
get_string_from_ascii      StringExtensions.GetStringFromAscii (ពិចារណាប្រើ `System.Text.Encoding.ASCII.GetString`_)
get_string_from_utf16      StringExtensions.GetStringFromUtf16 (ពិចារណាប្រើ `System.Text.Encoding.UTF16.GetString`_)
get_string_from_utf32      StringExtensions.GetStringFromUtf32 (ពិចារណាប្រើ `System.Text.Encoding.UTF32.GetString`_)
get_string_from_utf8       StringExtensions.GetStringFromUtf8 (ពិចារណាប្រើ `System.Text.Encoding.UTF8.GetString`_)
hex_encode                 StringExtensions.HexEncode (ពិចារណាប្រើ `System.Convert.ToHexString`_)
=========================  ================================================================================

.. note::

    .NET ផ្តល់នូវវិធីសាស្ត្រឧបករណ៍ប្រើប្រាស់ផ្លូវនៅក្រោមថ្នាក់
    `System.IO.Path`_។
    ពួកវាអាចត្រូវបានប្រើតែជាមួយផ្លូវ OS ដើមប៉ុណ្ណោះ មិនមែនផ្លូវ Godot ទេ
    (ផ្លូវដែលចាប់ផ្តើមដោយ ``res://`` ឬ ``user://``)។
    សូមមើល :ref:`doc_data_paths`។

.. _$ string interpolation: https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated
.. _double.ToString: https://learn.microsoft.com/en-us/dotnet/api/system.double.tostring
.. _double.TryParse: https://learn.microsoft.com/en-us/dotnet/api/system.double.tryparse
.. _float.ToString: https://learn.microsoft.com/en-us/dotnet/api/system.single.tostring
.. _float.TryParse: https://learn.microsoft.com/en-us/dotnet/api/system.single.tryparse
.. _int.Parse: https://learn.microsoft.com/en-us/dotnet/api/system.int32.parse
.. _int.ToString: https://learn.microsoft.com/en-us/dotnet/api/system.int32.tostring
.. _int.TryParse: https://learn.microsoft.com/en-us/dotnet/api/system.int32.tryparse
.. _long.Parse: https://learn.microsoft.com/en-us/dotnet/api/system.int64.parse
.. _long.ToString: https://learn.microsoft.com/en-us/dotnet/api/system.int64.tostring
.. _long.TryParse: https://learn.microsoft.com/en-us/dotnet/api/system.int64.tryparse
.. _uint.ToString: https://learn.microsoft.com/en-us/dotnet/api/system.uint32.tostring
.. _ulong.ToString: https://learn.microsoft.com/en-us/dotnet/api/system.uint64.tostring
.. _object.GetHashCode: https://learn.microsoft.com/en-us/dotnet/api/system.object.gethashcode
.. _RegEx: https://learn.microsoft.com/en-us/dotnet/standard/base-types/regular-expressions
.. _string constructor: https://learn.microsoft.com/en-us/dotnet/api/system.string.-ctor
.. _string[int]: https://learn.microsoft.com/en-us/dotnet/api/system.string.chars
.. _string.AsSpan: https://learn.microsoft.com/en-us/dotnet/api/system.memoryextensions.asspan
.. _string.Compare: https://learn.microsoft.com/en-us/dotnet/api/system.string.compare
.. _string.Contains: https://learn.microsoft.com/en-us/dotnet/api/system.string.contains
.. _string.EndsWith: https://learn.microsoft.com/en-us/dotnet/api/system.string.endswith
.. _string.Equals: https://learn.microsoft.com/en-us/dotnet/api/system.string.equals
.. _string.IndexOf: https://learn.microsoft.com/en-us/dotnet/api/system.string.indexof
.. _string.IndexOfAny: https://learn.microsoft.com/en-us/dotnet/api/system.string.indexofany
.. _string.Insert: https://learn.microsoft.com/en-us/dotnet/api/system.string.insert
.. _string.IsNullOrEmpty: https://learn.microsoft.com/en-us/dotnet/api/system.string.isnullorempty
.. _string.IsNullOrWhiteSpace: https://learn.microsoft.com/en-us/dotnet/api/system.string.isnullorwhitespace
.. _string.Join: https://learn.microsoft.com/en-us/dotnet/api/system.string.join
.. _string.LastIndexOf: https://learn.microsoft.com/en-us/dotnet/api/system.string.lastindexof
.. _string.LastIndexOfAny: https://learn.microsoft.com/en-us/dotnet/api/system.string.lastindexofany
.. _string.Length: https://learn.microsoft.com/en-us/dotnet/api/system.string.length
.. _string.PadLeft: https://learn.microsoft.com/en-us/dotnet/api/system.string.padleft
.. _string.PadRight: https://learn.microsoft.com/en-us/dotnet/api/system.string.padright
.. _string.Remove: https://learn.microsoft.com/en-us/dotnet/api/system.string.remove
.. _string.Replace: https://learn.microsoft.com/en-us/dotnet/api/system.string.replace
.. _string.Split: https://learn.microsoft.com/en-us/dotnet/api/system.string.split
.. _string.StartsWith: https://learn.microsoft.com/en-us/dotnet/api/system.string.startswith
.. _string.Substring: https://learn.microsoft.com/en-us/dotnet/api/system.string.substring
.. _string.Trim: https://learn.microsoft.com/en-us/dotnet/api/system.string.trim
.. _string.TrimEnd: https://learn.microsoft.com/en-us/dotnet/api/system.string.trimend
.. _string.TrimStart: https://learn.microsoft.com/en-us/dotnet/api/system.string.trimstart
.. _string.ToLower: https://learn.microsoft.com/en-us/dotnet/api/system.string.tolower
.. _string.ToUpper: https://learn.microsoft.com/en-us/dotnet/api/system.string.toupper
.. _StringBuilder: https://learn.microsoft.com/en-us/dotnet/api/system.text.stringbuilder
.. _System.Convert.FromHexString: https://learn.microsoft.com/en-us/dotnet/api/system.convert.fromhexstring
.. _System.Convert.ToHexString: https://learn.microsoft.com/en-us/dotnet/api/system.convert.tohexstring
.. _System.Globalization.NumberStyles.HexNumber: https://learn.microsoft.com/en-us/dotnet/api/system.globalization.numberstyles#system-globalization-numberstyles-hexnumber
.. _System.IO.Path: https://learn.microsoft.com/en-us/dotnet/api/system.io.path
.. _System.Security.Cryptography.MD5.HashData: https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.md5.hashdata
.. _System.Security.Cryptography.SHA1.HashData: https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.sha1.hashdata
.. _System.Security.Cryptography.SHA256.HashData: https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.sha256.hashdata
.. _System.Text.Encoding.ASCII.GetBytes: https://learn.microsoft.com/en-us/dotnet/api/system.text.asciiencoding.getbytes
.. _System.Text.Encoding.ASCII.GetString: https://learn.microsoft.com/en-us/dotnet/api/system.text.asciiencoding.getstring
.. _System.Text.Encoding.UTF16.GetBytes: https://learn.microsoft.com/en-us/dotnet/api/system.text.unicodeencoding.getbytes
.. _System.Text.Encoding.UTF16.GetString: https://learn.microsoft.com/en-us/dotnet/api/system.text.unicodeencoding.getstring
.. _System.Text.Encoding.UTF32.GetBytes: https://learn.microsoft.com/en-us/dotnet/api/system.text.utf32encoding.getbytes
.. _System.Text.Encoding.UTF32.GetString: https://learn.microsoft.com/en-us/dotnet/api/system.text.utf32encoding.getstring
.. _System.Text.Encoding.UTF8.GetBytes: https://learn.microsoft.com/en-us/dotnet/api/system.text.utf8encoding.getbytes
.. _System.Text.Encoding.UTF8.GetString: https://learn.microsoft.com/en-us/dotnet/api/system.text.utf8encoding.getstring
.. _System.Uri.EscapeDataString: https://learn.microsoft.com/en-us/dotnet/api/system.uri.escapedatastring
.. _System.Uri.UnescapeDataString: https://learn.microsoft.com/en-us/dotnet/api/system.uri.unescapedatastring

NodePath
--------

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា property ដែលមានឈ្មោះខុសគ្នា៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``is_empty()``        ``IsEmpty``
====================  ==============================================================

Signal
------

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា properties ជាមួយនឹងឈ្មោះរៀងៗខ្លួនដែលបានផ្លាស់ប្តូរ៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``get_name()``        ``Name``
``get_object()``      ``Owner``
====================  ==============================================================

ប្រភេទ ``Signal`` អនុវត្ត awaitable pattern ដែលមានន័យថាវាអាចត្រូវបានប្រើជាមួយ
ពាក្យគន្លឹះ ``await``។ សូមមើល :ref:`doc_c_sharp_differences_await`។

ជំនួសឱ្យការប្រើប្រាស់ប្រភេទ ``Signal`` វិធីដែលត្រូវបានណែនាំដើម្បីប្រើ Godot signals នៅក្នុង C# គឺ
ត្រូវប្រើ C# events ដែលបានបង្កើត។ សូមមើល :ref:`doc_c_sharp_signals`។

Callable
--------

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា properties ជាមួយនឹងឈ្មោះរៀងៗខ្លួនដែលបានផ្លាស់ប្តូរ៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``get_object()``      ``Target``
``get_method()``      ``Method``
====================  ==============================================================

បច្ចុប្បន្ន C# គាំទ្រ ``Callable`` ប្រសិនបើលក្ខខណ្ឌមួយក្នុងចំណោមលក្ខខណ្ឌខាងក្រោមត្រូវ៖

* ``Callable`` ត្រូវបានបង្កើតដោយប្រើប្រភេទ ``Callable`` របស់ C#។
* ``Callable`` គឺជាកំណែមូលដ្ឋាននៃ ``Callable`` របស់ម៉ាស៊ីនហ្គេម។ Custom ``Callable``\ s
  មិនត្រូវបានគាំទ្រទេ។ ``Callable`` គឺជា custom នៅពេលណាមួយនៃលក្ខខណ្ឌខាងក្រោមត្រូវ៖

  * ``Callable`` មានព័ត៌មានដែលបានភ្ជាប់ (``Callable``\ s ដែលបង្កើតជាមួយ ``bind``/``unbind`` មិនត្រូវបានគាំទ្រទេ)។
  * ``Callable`` ត្រូវបានបង្កើតពីភាសាផ្សេងទៀតតាមរយៈ GDExtension API។

វិធីសាស្ត្រមួយចំនួនដូចជា ``bind`` និង ``unbind`` មិនត្រូវបានអនុវត្តទេ សូមប្រើ lambdas ជំនួសវិញ៖

.. code-block:: csharp

    string name = "John Doe";
    Callable callable = Callable.From(() => SayHello(name));

    void SayHello(string name)
    {
        GD.Print($"Hello {name}");
    }

lambda ចាប់យកអថេរ ``name`` ដូច្នេះវាអាចត្រូវបានភ្ជាប់ទៅវិធីសាស្ត្រ ``SayHello``។

RID
---

ប្រភេទនេះត្រូវបានដាក់ឈ្មោះថា ``Rid`` នៅក្នុង C# ដើម្បីអនុវត្តតាមទម្លាប់ដាក់ឈ្មោះរបស់ .NET។

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា properties ជាមួយនឹងឈ្មោះរៀងៗខ្លួនដែលបានផ្លាស់ប្តូរ៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``get_id()``          ``Id``
``is_valid()``        ``IsValid``
====================  ==============================================================

Basis
-----

Structs មិនអាចមាន parameterless constructors នៅក្នុង C# បានទេ។ ដូច្នេះ ``new Basis()``
ចាប់ផ្តើមសមាជិក primitive ទាំងអស់ទៅតម្លៃលំនាំដើមរបស់ពួកវា។ សូមប្រើ ``Basis.Identity``
សម្រាប់សមមូលនៃ ``Basis()`` នៅក្នុង GDScript និង C++។

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា property ដែលមានឈ្មោះខុសគ្នា៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``get_scale()``       ``Scale``
====================  ==============================================================

Transform2D
-----------

Structs មិនអាចមាន parameterless constructors នៅក្នុង C# បានទេ។ ដូច្នេះ ``new Transform2D()``
ចាប់ផ្តើមសមាជិក primitive ទាំងអស់ទៅតម្លៃលំនាំដើមរបស់ពួកវា។
សូមប្រើ ``Transform2D.Identity`` សម្រាប់សមមូលនៃ ``Transform2D()`` នៅក្នុង GDScript និង C++។

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា properties ជាមួយនឹងឈ្មោះរៀងៗខ្លួនដែលបានផ្លាស់ប្តូរ៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``get_rotation()``    ``Rotation``
``get_scale()``       ``Scale``
``get_skew()``        ``Skew``
====================  ==============================================================

Transform3D
-----------

Structs មិនអាចមាន parameterless constructors នៅក្នុង C# បានទេ។ ដូច្នេះ ``new Transform3D()``
ចាប់ផ្តើមសមាជិក primitive ទាំងអស់ទៅតម្លៃលំនាំដើមរបស់ពួកវា។
សូមប្រើ ``Transform3D.Identity`` សម្រាប់សមមូលនៃ ``Transform3D()`` នៅក្នុង GDScript និង C++។

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា properties ជាមួយនឹងឈ្មោះរៀងៗខ្លួនដែលបានផ្លាស់ប្តូរ៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``get_rotation()``    ``Rotation``
``get_scale()``       ``Scale``
====================  ==============================================================

Rect2
-----

field ខាងក្រោមត្រូវបានបម្លែងទៅជា property ដែលមានឈ្មោះខុសគ្នា *បន្តិចបន្តួច*៖

================  ==================================================================
GDScript          C#
================  ==================================================================
``end``           ``End``
================  ==================================================================

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា property ដែលមានឈ្មោះខុសគ្នា៖

================  ==================================================================
GDScript          C#
================  ==================================================================
``get_area()``    ``Area``
================  ==================================================================

Rect2i
------

ប្រភេទនេះត្រូវបានដាក់ឈ្មោះថា ``Rect2I`` នៅក្នុង C# ដើម្បីអនុវត្តតាមទម្លាប់ដាក់ឈ្មោះរបស់ .NET។

field ខាងក្រោមត្រូវបានបម្លែងទៅជា property ដែលមានឈ្មោះខុសគ្នា *បន្តិចបន្តួច*៖

================  ==================================================================
GDScript          C#
================  ==================================================================
``end``           ``End``
================  ==================================================================

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា property ដែលមានឈ្មោះខុសគ្នា៖

================  ==================================================================
GDScript          C#
================  ==================================================================
``get_area()``    ``Area``
================  ==================================================================

AABB
----

ប្រភេទនេះត្រូវបានដាក់ឈ្មោះថា ``Aabb`` នៅក្នុង C# ដើម្បីអនុវត្តតាមទម្លាប់ដាក់ឈ្មោះរបស់ .NET។

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា property ដែលមានឈ្មោះខុសគ្នា៖

================  ==================================================================
GDScript          C#
================  ==================================================================
``get_volume()``  ``Volume``
================  ==================================================================

Quaternion
----------

Structs មិនអាចមាន parameterless constructors នៅក្នុង C# បានទេ។ ដូច្នេះ ``new Quaternion()``
ចាប់ផ្តើមសមាជិក primitive ទាំងអស់ទៅតម្លៃលំនាំដើមរបស់ពួកវា។
សូមប្រើ ``Quaternion.Identity`` សម្រាប់សមមូលនៃ ``Quaternion()`` នៅក្នុង GDScript និង C++។

Projection
----------

Structs មិនអាចមាន parameterless constructors នៅក្នុង C# បានទេ។ ដូច្នេះ ``new Projection()``
ចាប់ផ្តើមសមាជិក primitive ទាំងអស់ទៅតម្លៃលំនាំដើមរបស់ពួកវា។
សូមប្រើ ``Projection.Identity`` សម្រាប់សមមូលនៃ ``Projection()`` នៅក្នុង GDScript និង C++។

Color
-----

Structs មិនអាចមាន parameterless constructors នៅក្នុង C# បានទេ។ ដូច្នេះ ``new Color()``
ចាប់ផ្តើមសមាជិក primitive ទាំងអស់ទៅតម្លៃលំនាំដើមរបស់ពួកវា (ដែលតំណាងឱ្យពណ៌ខ្មៅថ្លា)។
សូមប្រើ ``Colors.Black`` សម្រាប់សមមូលនៃ ``Color()`` នៅក្នុង GDScript និង C++។

វិធីសាស្ត្រសកល ``Color8`` ដើម្បីបង្កើត Color ពី bytes មានជាវិធីសាស្ត្រ static
នៅក្នុងប្រភេទ Color។

Color constants មាននៅក្នុងថ្នាក់ static ``Colors`` ជា readonly properties។

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជា property ដែលមានឈ្មោះខុសគ្នា៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``get_luminance()``   ``Luminance``
====================  ==============================================================

វិធីសាស្ត្រខាងក្រោមត្រូវបានបម្លែងទៅជាវិធីសាស្ត្រដែលមានឈ្មោះខុសគ្នា៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``html(String)``      ``FromHtml(ReadOnlySpan<char>)``
====================  ==============================================================

វិធីសាស្ត្រខាងក្រោមមានជា constructors៖

====================  ==============================================================
GDScript              C#
====================  ==============================================================
``hex(int)``          ``Color(uint)``
``hex64(int)``        ``Color(ulong)``
====================  ==============================================================

Array
-----

សមមូលនៃ packed arrays គឺ ``System.Array``។

សូមមើលផងដែរ :ref:`PackedArray នៅក្នុង C# <doc_c_sharp_collections_packedarray>`។

ប្រើ ``Godot.Collections.Array`` សម្រាប់ ``Variant`` array ដែលគ្មានប្រភេទកំណត់។
``Godot.Collections.Array<T>`` គឺជា wrapper ដែលមានសុវត្ថិភាពប្រភេទទិន្នន័យជុំវិញ ``Godot.Collections.Array``។

សូមមើលផងដែរ :ref:`Array នៅក្នុង C# <doc_c_sharp_collections_array>`។

Dictionary
----------

ប្រើ ``Godot.Collections.Dictionary`` សម្រាប់ ``Variant`` dictionary ដែលគ្មានប្រភេទកំណត់។
``Godot.Collections.Dictionary<TKey, TValue>`` គឺជា wrapper ដែលមានសុវត្ថិភាពប្រភេទទិន្នន័យជុំវិញ ``Godot.Collections.Dictionary``។

សូមមើលផងដែរ :ref:`Dictionary នៅក្នុង C# <doc_c_sharp_collections_dictionary>`។

Variant
-------

``Godot.Variant`` ត្រូវបានប្រើដើម្បីតំណាងឱ្យប្រភេទ :ref:`Variant <class_Variant>` ដើមរបស់ Godot។
ប្រភេទ :ref:`Variant-compatible <c_sharp_variant_compatible_types>` ណាមួយអាចត្រូវបានបម្លែងពី/ទៅវាបាន។

សូមមើលផងដែរ៖ :ref:`doc_c_sharp_variant`។

ការទំនាក់ទំនងជាមួយភាសាស្គ្រីបផ្សេងទៀត
--------------------------------------

នេះត្រូវបានពន្យល់យ៉ាងទូលំទូលាយនៅក្នុង :ref:`doc_cross_language_scripting`។

.. _doc_c_sharp_differences_await:

ពាក្យគន្លឹះ ``await`` (``await`` keyword)
-----------------------------------------

អ្វីដែលស្រដៀងនឹងពាក្យគន្លឹះ ``await`` របស់ GDScript អាចសម្រេចបានជាមួយ
`ពាក្យគន្លឹះ await <https://docs.microsoft.com/en-US/dotnet/csharp/language-reference/keywords/await>`_ របស់ C#។

ពាក្យគន្លឹះ ``await`` នៅក្នុង C# អាចត្រូវបានប្រើជាមួយកន្សោម awaitable ណាមួយ។ វាត្រូវបានប្រើជាទូទៅ
ជាមួយ operands នៃប្រភេទ `Task`_, `Task<TResult>`_, `ValueTask`_, ឬ `ValueTask<TResult>`_។

កន្សោម ``t`` គឺ awaitable ប្រសិនបើលក្ខខណ្ឌមួយក្នុងចំណោមលក្ខខណ្ឌខាងក្រោមត្រូវ៖

* ``t`` មានប្រភេទ compile-time ជា ``dynamic``។
* ``t`` មាន instance ឬ extension method ដែលអាចចូលប្រើបានហៅថា ``GetAwaiter`` ដោយគ្មាន
  ប៉ារ៉ាម៉ែត្រ និងគ្មានប៉ារ៉ាម៉ែត្រប្រភេទ (type parameters) ហើយប្រភេទត្រឡប់ ``A`` ដែលលក្ខខណ្ឌខាងក្រោម
  ទាំងអស់ត្រូវ៖

  * ``A`` អនុវត្ត interface ``System.Runtime.CompilerServices.INotifyCompletion``។
  * ``A`` មាន instance property ``IsCompleted`` ដែលអាចចូលប្រើបាន និងអាចអានបាននៃប្រភេទ ``bool``។
  * ``A`` មាន instance method ``GetResult`` ដែលអាចចូលប្រើបានដោយគ្មានប៉ារ៉ាម៉ែត្រ និងគ្មាន
    ប៉ារ៉ាម៉ែត្រប្រភេទ។

.. _Task: https://learn.microsoft.com/en-us/dotnet/api/system.threading.tasks.task
.. _Task<TResult>: https://learn.microsoft.com/en-us/dotnet/api/system.threading.tasks.task-1
.. _ValueTask: https://learn.microsoft.com/en-us/dotnet/api/system.threading.tasks.valuetask
.. _ValueTask<TResult>: https://learn.microsoft.com/en-us/dotnet/api/system.threading.tasks.valuetask-1

សមមូលនៃការ await signal នៅក្នុង GDScript អាចសម្រេចបានជាមួយពាក្យគន្លឹះ ``await`` និង
``GodotObject.ToSignal``។

ឧទាហរណ៍៖

.. code-block:: csharp

  public async Task SomeFunction()
  {
      await ToSignal(timer, Timer.SignalName.Timeout);
      GD.Print("After timeout");
  }
