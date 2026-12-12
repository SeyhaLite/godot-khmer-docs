.. _doc_using_transforms:

ការប្រើប្រាស់ 3D transforms
~~~~~~~~~~~~~~~~~~~~~~~~~~~

សេចក្តីផ្តើម
------------

ប្រសិនបើអ្នកមិនធ្លាប់បង្កើតហ្គេម 3D ពីមុនមកទេ ការធ្វើការជាមួយការបង្វិល (rotations) ក្នុងវិមាត្រទាំងបីអាចជារឿងច្របូកច្របល់នៅពេលដំបូង។
ដោយមកពី 2D របៀបគិតតាមធម្មជាតិគឺស្រដៀងនឹង *"អូ វាដូចជាការបង្វិលក្នុង 2D ដែរ គ្រាន់តែឥឡូវនេះការបង្វិលកើតឡើងក្នុងអ័ក្ស X, Y និង Z"*។

នៅពេលដំបូង រឿងនេះមើលទៅងាយស្រួល។ សម្រាប់ហ្គេមសាមញ្ញៗ របៀបគិតបែបនេះអាចគ្រប់គ្រាន់ផងដែរ។ ជាអកុសល ជារឿយៗវាមិនត្រឹមត្រូវទេ។

មុំនៅក្នុងវិមាត្រទាំងបីជាទូទៅត្រូវបានគេហៅថា "Euler Angles"។

.. image:: img/transforms_euler.webp

Euler angles ត្រូវបានណែនាំដោយគណិតវិទូ Leonhard Euler នៅដើមទសវត្សរ៍ឆ្នាំ 1700។

.. image:: img/transforms_euler_himself.png

វិធីតំណាងឱ្យការបង្វិល 3D នេះគឺជារបកគំហើញដ៏អស្ចារ្យនៅពេលនោះ ប៉ុន្តែវាមានចំណុចខ្វះខាតជាច្រើននៅពេលប្រើក្នុងការអភិវឌ្ឍហ្គេម (ដែលជាអ្វីដែលគួររំពឹងទុកពីបុរសពាក់មួកកំប្លែងម្នាក់នោះ)។
គំនិតនៃឯកសារនេះគឺដើម្បីពន្យល់ពីមូលហេតុ ក៏ដូចជាគូសបញ្ជាក់ពីការអនុវត្តល្អបំផុតសម្រាប់ការដោះស្រាយ transforms នៅពេលសរសេរកម្មវិធីហ្គេម 3D។


បញ្ហារបស់ Euler angles
----------------------

ទោះបីជាវាអាចមើលទៅសមហេតុផលដែលអ័ក្សនីមួយៗមានការបង្វិលក៏ដោយ ការពិតគឺវាមិនអាចអនុវត្តជាក់ស្តែងបានល្អឡើយ។

លំដាប់អ័ក្ស (Axis order)
========================

មូលហេតុចម្បងសម្រាប់រឿងនេះគឺមិនមានវិធី *តែមួយគត់ (unique)* ដើម្បីបង្កើតទិសដៅ (orientation) ពីមុំទាំងនោះទេ។ មិនមានអនុគមន៍គណិតវិទ្យាស្តង់ដារណាដែល
ទទួលយកមុំទាំងអស់ជាមួយគ្នា ហើយបង្កើតការបង្វិល 3D ពិតប្រាកដឡើយ។ វិធីតែមួយគត់ដែលទិសដៅអាចត្រូវបានបង្កើតពីមុំ គឺការបង្វិលវត្ថុម្តងមួយមុំៗ
ក្នុង *លំដាប់តាមចិត្ត (arbitrary order)*។

នេះអាចត្រូវបានធ្វើដោយបង្វិលក្នុងអ័ក្ស *X* មុន បន្ទាប់មក *Y* ហើយបន្ទាប់មក *Z*។ ម្យ៉ាងទៀត អ្នកអាចបង្វិលក្នុង *Y* មុន បន្ទាប់មក *Z* និងចុងក្រោយក្នុង *X*។ អ្វីក៏ដំណើរការដែរ
ប៉ុន្តែអាស្រ័យលើលំដាប់ ទិសដៅចុងក្រោយរបស់វត្ថុនឹង *មិនប្រាកដថាដូចគ្នាទេ*។ ពិតណាស់ នេះមានន័យថាមានវិធីជាច្រើនដើម្បីបង្កើតទិសដៅ
ពីមុំ 3 ផ្សេងគ្នា អាស្រ័យលើ *លំដាប់នៃការបង្វិល*។

ខាងក្រោមនេះជារូបភាពបង្ហាញពីអ័ក្សបង្វិល (តាមលំដាប់ X, Y, Z) នៅក្នុង gimbal (ពី Wikipedia)។ ដូចដែលអ្នកអាចឃើញ ទិសដៅនៃអ័ក្សនីមួយៗអាស្រ័យលើការបង្វិលរបស់អ័ក្សមុន៖

.. image:: img/transforms_gimbal.gif

អ្នកប្រហែលជាឆ្ងល់ថាតើរឿងនេះប៉ះពាល់ដល់អ្នកយ៉ាងដូចម្តេច។ ចូរក្រឡេកមើលឧទាហរណ៍ជាក់ស្តែងមួយ៖

ស្រមៃថាអ្នកកំពុងធ្វើការលើ first-person controller (ឧ. ហ្គេម FPS)។ ការរំកិលកណ្ដុរទៅឆ្វេង និងស្តាំគ្រប់គ្រងមុំមើលរបស់អ្នកស្របនឹងដី ខណៈពេលដែលការរំកិលវាឡើងលើ និងចុះក្រោមផ្លាស់ទីទិដ្ឋភាពអ្នកលេងឡើងលើ និងចុះក្រោម។

ក្នុងករណីនេះ ដើម្បីសម្រេចបានបែបផែនដែលចង់បាន ការបង្វិលត្រូវតែអនុវត្តមុនគេនៅលើអ័ក្ស *Y* ("ឡើងលើ" ក្នុងករណីនេះ ព្រោះ Godot ប្រើទិសដៅ "Y-Up") បន្ទាប់មកតាមដោយការបង្វិលនៅលើអ័ក្ស *X*។

.. image:: img/transforms_rotate1.gif

ប្រសិនបើយើងអនុវត្តការបង្វិលនៅលើអ័ក្ស *X* មុន ហើយបន្ទាប់មកក្នុង *Y* បែបផែននឹងមិនដូចការចង់បានឡើយ៖

.. image:: img/transforms_rotate2.gif

អាស្រ័យលើប្រភេទហ្គេម ឬបែបផែនដែលចង់បាន លំដាប់ដែលអ្នកចង់ឱ្យការបង្វិលអ័ក្សត្រូវបានអនុវត្តអាចខុសគ្នា។ ដូច្នេះ ការអនុវត្តការបង្វិលក្នុង X, Y, និង Z មិនគ្រប់គ្រាន់ទេ៖ អ្នកក៏ត្រូវការ *លំដាប់បង្វិល (rotation order)* ផងដែរ។

Interpolation
=============

បញ្ហាមួយទៀតជាមួយការប្រើ Euler angles គឺ interpolation។ ស្រមៃថាអ្នកចង់ផ្លាស់ប្តូររវាងទីតាំងកាមេរ៉ា ឬសត្រូវពីរផ្សេងគ្នា (រួមទាំងការបង្វិល)។ វិធីសមហេតុផលមួយដើម្បីដោះស្រាយរឿងនេះ គឺការ interpolate មុំពីទីតាំងមួយទៅទីតាំងបន្ទាប់។ គេនឹងរំពឹងថាវាមើលទៅដូចនេះ៖

.. image:: img/transforms_interpolate1.gif

ប៉ុន្តែវាមិនតែងតែមានបែបផែនដូចការរំពឹងទុកនៅពេលប្រើមុំឡើយ៖

.. image:: img/transforms_interpolate2.gif

កាមេរ៉ាពិតជាបានបង្វិលទៅទិសដៅផ្ទុយទៅវិញ!

មានហេតុផលមួយចំនួនដែលរឿងនេះអាចកើតឡើង៖

* ការបង្វិលមិនផ្គូផ្គងលីនេអ៊ែរទៅនឹងទិសដៅទេ ដូច្នេះការ interpolate ពួកវាមិនតែងតែផ្តល់លទ្ធផលជាផ្លូវខ្លីបំផុតឡើយ (ឧ. ការទៅពី ``270`` ទៅ ``0`` ដឺក្រេ មិនដូចគ្នានឹងការទៅពី ``270`` ទៅ ``360`` ទេ ទោះបីជាមុំទាំងនោះមានតម្លៃស្មើគ្នាក៏ដោយ)។
* Gimbal lock កំពុងកើតឡើង (អ័ក្សបង្វិលដំបូង និងចុងក្រោយតម្រឹមត្រង់គ្នា ដូច្នេះ degree of freedom មួយត្រូវបានបាត់បង់)។ សូមមើល `ទំព័រ Wikipedia អំពី Gimbal Lock <https://en.wikipedia.org/wiki/Gimbal_lock>`_ សម្រាប់ការពន្យល់លម្អិតអំពីបញ្ហានេះ។

និយាយថាទេចំពោះ Euler angles
============================

លទ្ធផលនៃរឿងទាំងអស់នេះគឺថា អ្នក **មិនគួរប្រើ** លក្ខណៈសម្បត្តិ ``rotation`` របស់ណូដ :ref:`class_Node3D` នៅក្នុង Godot សម្រាប់ហ្គេមឡើយ។ វាមាននៅទីនោះសម្រាប់ប្រើជាចម្បងនៅក្នុង editor ដើម្បីភាពស៊ីសង្វាក់គ្នាជាមួយម៉ាស៊ីន 2D និងសម្រាប់ការបង្វិលសាមញ្ញៗ (ជាទូទៅតែមួយអ័ក្ស ឬពីរអ័ក្សក្នុងករណីមានកំណត់)។ ទោះបីជាអ្នកចង់ប្រើវាយ៉ាងណាក៏ដោយ កុំប្រើវា។

ផ្ទុយទៅវិញ មានវិធីប្រសើរជាងនេះដើម្បីដោះស្រាយបញ្ហាការបង្វិលរបស់អ្នក។

ការណែនាំអំពី transforms
------------------------

Godot ប្រើប្រភេទទិន្នន័យ :ref:`class_Transform3D` សម្រាប់ទិសដៅ។ ណូដ :ref:`class_Node3D` នីមួយៗមានលក្ខណៈសម្បត្តិ ``transform`` ដែលទាក់ទងនឹង transform របស់ណូដមេ ប្រសិនបើណូដមេជាប្រភេទដែលទទួលមរតកពី Node3D។

វាក៏អាចចូលប្រើ world coordinate transform តាមរយៈលក្ខណៈសម្បត្តិ ``global_transform`` ផងដែរ។

Transform មួយមាន :ref:`class_Basis` (អនុលក្ខណៈសម្បត្តិ transform.basis) ដែលមានវ៉ិចទ័រ :ref:`class_Vector3` ចំនួនបី។ វាត្រូវបានចូលប្រើតាមរយៈលក្ខណៈសម្បត្តិ ``transform.basis`` ហើយអាចចូលប្រើដោយផ្ទាល់ដោយ ``transform.basis.x``, ``transform.basis.y``, និង ``transform.basis.z``។ វ៉ិចទ័រនីមួយៗចង្អុលទៅទិសដៅដែលអ័ក្សរបស់វាត្រូវបានបង្វិល ដូច្នេះពួកវាពិពណ៌នាយ៉ាងមានប្រសិទ្ធភាពនូវការបង្វិលសរុបរបស់ណូដ។ មាត្រដ្ឋាន (ដរាបណាវាស្មើគ្នា) ក៏អាចត្រូវបានទាញយកពីប្រវែងនៃអ័ក្សទាំងនោះផងដែរ។ *Basis* ក៏អាចត្រូវបានបកស្រាយជាម៉ាទ្រីស 3x3 និងប្រើជា ``transform.basis[x][y]``។

Basis លំនាំដើម (មិនទាន់កែប្រែ) គឺស្រដៀងនឹង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var basis = Basis()
    # Contains the following default values:
    basis.x = Vector3(1, 0, 0) # Vector pointing along the X axis
    basis.y = Vector3(0, 1, 0) # Vector pointing along the Y axis
    basis.z = Vector3(0, 0, 1) # Vector pointing along the Z axis

 .. code-tab:: csharp

    // Due to technical limitations on structs in C# the default
    // constructor will contain zero values for all fields.
    var defaultBasis = new Basis();
    GD.Print(defaultBasis); // prints: ((0, 0, 0), (0, 0, 0), (0, 0, 0))

    // Instead we can use the Identity property.
    var identityBasis = Basis.Identity;
    GD.Print(identityBasis.X); // prints: (1, 0, 0)
    GD.Print(identityBasis.Y); // prints: (0, 1, 0)
    GD.Print(identityBasis.Z); // prints: (0, 0, 1)

    // The Identity basis is equivalent to:
    var basis = new Basis(Vector3.Right, Vector3.Up, Vector3.Back);
    GD.Print(basis); // prints: ((1, 0, 0), (0, 1, 0), (0, 0, 1))

នេះក៏ស្រដៀងនឹងម៉ាទ្រីសឯកតា (identity matrix) 3x3 ផងដែរ។

តាមទម្លាប់របស់ OpenGL ``X`` គឺជាអ័ក្ស *ស្តាំ (Right)*, ``Y`` គឺជាអ័ក្ស *ឡើងលើ (Up)* និង ``Z`` គឺជាអ័ក្ស *ទៅមុខ (Forward)*។

រួមជាមួយនឹង *basis* transform ក៏មាន *origin* ផងដែរ។ នេះគឺជា *Vector3* ដែលបញ្ជាក់ថាតើ transform នេះនៅឆ្ងាយពីចំណុចដើមពិតប្រាកដ ``(0, 0, 0)`` ប៉ុណ្ណា។ ដោយរួមបញ្ចូល *basis* ជាមួយនឹង *origin* *transform* តំណាងយ៉ាងមានប្រសិទ្ធភាពនូវការផ្លាស់ទី (translation), ការបង្វិល (rotation), និងមាត្រដ្ឋាន (scale) តែមួយគត់នៅក្នុងលំហ។

.. image:: img/transforms_camera.png


វិធីមួយដើម្បីមើលឃើញ transform គឺមើលទៅ 3D gizmo របស់វត្ថុនៅពេលស្ថិតក្នុងម៉ូដ "local space"។

.. image:: img/transforms_local_space.png

ព្រួញរបស់ gizmo បង្ហាញអ័ក្ស ``X``, ``Y``, និង ``Z`` (ជាពណ៌ក្រហម បៃតង និងខៀវរៀងគ្នា) នៃ basis ខណៈដែលចំណុចកណ្តាលរបស់ gizmo ស្ថិតនៅត្រង់ origin របស់វត្ថុ។

.. image:: img/transforms_gizmo.png

សម្រាប់ព័ត៌មានបន្ថែមអំពីគណិតវិទ្យានៃវ៉ិចទ័រ និង transforms សូមអានមេរៀន :ref:`doc_vector_math`។

ការកែសម្រួល transforms
======================

ជាការពិតណាស់ transforms មិនងាយស្រួលកែសម្រួលដូចមុំទេ ហើយក៏មានបញ្ហាផ្ទាល់ខ្លួនរបស់វាដែរ។

វាអាចទៅរួចក្នុងការបង្វិល transform ដោយគុណ basis របស់វាជាមួយ basis មួយទៀត (នេះហៅថា accumulation) ឬដោយប្រើ methods សម្រាប់បង្វិល។

.. tabs::
 .. code-tab:: gdscript GDScript

    var axis = Vector3(1, 0, 0) # Or Vector3.RIGHT
    var rotation_amount = 0.1
    # Rotate the transform around the X axis by 0.1 radians.
    transform.basis = Basis(axis, rotation_amount) * transform.basis
    # shortened
    transform.basis = transform.basis.rotated(axis, rotation_amount)

 .. code-tab:: csharp

    Transform3D transform = Transform;
    Vector3 axis = new Vector3(1, 0, 0); // Or Vector3.Right
    float rotationAmount = 0.1f;

    // Rotate the transform around the X axis by 0.1 radians.
    transform.Basis = new Basis(axis, rotationAmount) * transform.Basis;
    // shortened
    transform.Basis = transform.Basis.Rotated(axis, rotationAmount);

    Transform = transform;

Method មួយនៅក្នុង Node3D ជួយសម្រួលរឿងនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Rotate the transform around the X axis by 0.1 radians.
    rotate(Vector3(1, 0, 0), 0.1)
    # shortened
    rotate_x(0.1)

 .. code-tab:: csharp

    // Rotate the transform around the X axis by 0.1 radians.
    Rotate(new Vector3(1, 0, 0), 0.1f);
    // shortened
    RotateX(0.1f);

នេះបង្វិលណូដធៀបនឹងណូដមេ។

ដើម្បីបង្វិលធៀបនឹង object space (transform ផ្ទាល់របស់ណូដ) សូមប្រើវិធីខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Rotate around the object's local X axis by 0.1 radians.
    rotate_object_local(Vector3(1, 0, 0), 0.1)

 .. code-tab:: csharp

    // Rotate around the object's local X axis by 0.1 radians.
    RotateObjectLocal(new Vector3(1, 0, 0), 0.1f);

អ័ក្សគួរតែត្រូវបានកំណត់នៅក្នុងប្រព័ន្ធកូអរដោនេមូលដ្ឋាន (local coordinate system) របស់វត្ថុ។ ឧទាហរណ៍ ដើម្បីបង្វិលជុំវិញអ័ក្ស X, Y, ឬ Z មូលដ្ឋានរបស់វត្ថុ សូមប្រើ ``Vector3.RIGHT`` សម្រាប់អ័ក្ស X, ``Vector3.UP`` សម្រាប់អ័ក្ស Y, និង ``Vector3.FORWARD`` សម្រាប់អ័ក្ស Z។

កំហុសភាពជាក់លាក់ (Precision errors)
=====================================

ការធ្វើប្រតិបត្តិការជាបន្តបន្ទាប់លើ transforms នឹងបណ្តាលឱ្យបាត់បង់ភាពជាក់លាក់ដោយសារកំហុស floating-point។ នេះមានន័យថាមាត្រដ្ឋាននៃអ័ក្សនីមួយៗអាចលែងជា ``1.0`` ពិតប្រាកដទៀតហើយ ហើយពួកវាអាចមិនកែងគ្នា ``90`` ដឺក្រេពិតប្រាកដឡើយ។

ប្រសិនបើ transform ត្រូវបានបង្វិលរៀងរាល់ស៊ុម វានឹងចាប់ផ្តើមខូចទ្រង់ទ្រាយបន្តិចម្តងៗតាមពេលវេលា។ រឿងនេះមិនអាចជៀសវាងបានទេ។

មានវិធីពីរយ៉ាងផ្សេងគ្នាដើម្បីដោះស្រាយរឿងនេះ។ វិធីទីមួយគឺ *orthonormalize* transform បន្ទាប់ពីរយៈពេលខ្លះ (ប្រហែលជាម្តងក្នុងមួយស៊ុមប្រសិនបើអ្នកកែប្រែវារៀងរាល់ស៊ុម)៖

.. tabs::
 .. code-tab:: gdscript GDScript

    transform = transform.orthonormalized()

 .. code-tab:: csharp

    transform = transform.Orthonormalized();

នេះនឹងធ្វើឱ្យអ័ក្សទាំងអស់មានប្រវែង ``1.0`` ម្តងទៀត និងកែងគ្នា ``90`` ដឺក្រេ។ ទោះជាយ៉ាងណា មាត្រដ្ឋានណាមួយដែលបានអនុវត្តលើ transform នឹងត្រូវបាត់បង់។

វាត្រូវបានណែនាំឱ្យអ្នកកុំធ្វើមាត្រដ្ឋានណូដដែលនឹងត្រូវកែសម្រួល។ សូមធ្វើមាត្រដ្ឋានណូដកូនរបស់ពួកវាជំនួសវិញ (ដូចជា MeshInstance3D)។ ប្រសិនបើអ្នកចាំបាច់ត្រូវតែធ្វើមាត្រដ្ឋានណូដ សូមអនុវត្តវាឡើងវិញនៅចុងបញ្ចប់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    transform = transform.orthonormalized()
    transform = transform.scaled(scale)

 .. code-tab:: csharp

    transform = transform.Orthonormalized();
    transform = transform.Scaled(scale);

ការទទួលបានព័ត៌មាន
=================

មកដល់ត្រង់ចំណុចនេះ អ្នកប្រហែលជាកំពុងគិតថា៖ **"អូខេ ប៉ុន្តែតើខ្ញុំទទួលបានមុំពី transform ដោយរបៀបណា?"**។ ចម្លើយម្តងទៀតគឺ៖ អ្នកមិនចាំបាច់យកវាទេ។ អ្នកត្រូវប្រឹងប្រែងឱ្យអស់ពីសមត្ថភាពដើម្បីឈប់គិតជាមុំ។

ស្រមៃថាអ្នកត្រូវបាញ់គ្រាប់កាំភ្លើងក្នុងទិសដៅដែលអ្នកលេងរបស់អ្នកកំពុងបែរមុខទៅ។ គ្រាន់តែប្រើអ័ក្សទៅមុខ (forward axis)។

.. tabs::
 .. code-tab:: gdscript GDScript

    # On RigidBody3D.

    # Keep in mind that -Z is forward.
    bullet.transform = transform
    bullet.linear_velocity = -transform.basis.z * BULLET_SPEED

 .. code-tab:: csharp

    // On RigidBody3D.

    // Keep in mind that -Z is forward.
    bullet.Transform = Transform;
    bullet.LinearVelocity = -Transform.Basis.Z * BulletSpeed;

តើសត្រូវកំពុងមើលមកអ្នកលេងឬទេ? ប្រើ dot product សម្រាប់រឿងនេះ (សូមមើលមេរៀន :ref:`doc_vector_math` សម្រាប់ការពន្យល់អំពី dot product)៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Get the direction vector from player to enemy
    var direction = enemy.transform.origin - player.transform.origin
    if direction.dot(enemy.transform.basis.z) > 0:
        enemy.im_watching_you(player)

 .. code-tab:: csharp

    // Get the direction vector from player to enemy
    Vector3 direction = enemy.Transform.Origin - player.Transform.Origin;
    if (direction.Dot(enemy.Transform.Basis.Z) > 0)
    {
        enemy.ImWatchingYou(player);
    }

ដើរទៅឆ្វេង (Strafe left)៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # On CharacterBody3D.

    # Keep in mind that -X is left.
    if Input.is_action_pressed("strafe_left"):
        velocity = -transform.basis.x * MOVE_SPEED

    move_and_slide()

 .. code-tab:: csharp

    // On CharacterBody3D.

    // Keep in mind that -X is left.
    if (Input.IsActionPressed("strafe_left"))
    {
        Velocity = -Transform.Basis.X * MoveSpeed;
    }

    MoveAndSlide();

លោត (Jump)៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # On CharacterBody3D.

    # Keep in mind that +Y is up.
    if Input.is_action_just_pressed("jump"):
        velocity.y = JUMP_SPEED

    move_and_slide()

 .. code-tab:: csharp

    // On CharacterBody3D.

    // Keep in mind that +Y is up.
    if (Input.IsActionJustPressed("jump"))
    {
        Velocity = Vector3.Up * JumpSpeed;
    }

    MoveAndSlide();

ឥរិយាបថ និងតក្កវិជ្ជាទូទៅទាំងអស់អាចត្រូវបានធ្វើដោយគ្រាន់តែប្រើវ៉ិចទ័រប៉ុណ្ណោះ។

ការកំណត់ព័ត៌មាន
===============

ជាការពិតណាស់ មានករណីដែលអ្នកចង់កំណត់ព័ត៌មានទៅឱ្យ transform។ ស្រមៃមើល first person controller ឬកាមេរ៉ាវិលជុំវិញ។ ករណីទាំងនោះពិតជាត្រូវធ្វើដោយប្រើមុំ ព្រោះអ្នក *ពិតជាចង់* ឱ្យ transforms កើតឡើងតាមលំដាប់ជាក់លាក់មួយ។

សម្រាប់ករណីបែបនេះ សូមរក្សាមុំ និងការបង្វិល *នៅខាងក្រៅ* transform ហើយកំណត់ពួកវារៀងរាល់ស៊ុម។ កុំព្យាយាមទាញយក និងប្រើវាឡើងវិញ ព្រោះ transform មិនត្រូវបានបង្កើតឡើងដើម្បីប្រើតាមរបៀបនេះទេ។

ឧទាហរណ៍នៃការមើលជុំវិញ បែប FPS៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # accumulators
    var rot_x = 0
    var rot_y = 0

    func _input(event):
        if event is InputEventMouseMotion and event.button_mask & 1:
            # modify accumulated mouse rotation
            rot_x -= event.screen_relative.x * LOOKAROUND_SPEED
            rot_y -= event.screen_relative.y * LOOKAROUND_SPEED
            transform.basis = Basis() # reset rotation
            rotate_object_local(Vector3(0, 1, 0), rot_x) # first rotate in Y
            rotate_object_local(Vector3(1, 0, 0), rot_y) # then rotate in X

 .. code-tab:: csharp

    // accumulators
    private float _rotationX = 0f;
    private float _rotationY = 0f;

    public override void _Input(InputEvent @event)
    {
        if (@event is InputEventMouseMotion mouseMotion)
        {
            // modify accumulated mouse rotation
            _rotationX -= mouseMotion.ScreenRelative.X * LookAroundSpeed;
            _rotationY -= mouseMotion.ScreenRelative.Y * LookAroundSpeed;

            // reset rotation
            Transform3D transform = Transform;
            transform.Basis = Basis.Identity;
            Transform = transform;

            RotateObjectLocal(Vector3.Up, _rotationX); // first rotate about Y
            RotateObjectLocal(Vector3.Right, _rotationY); // then rotate about X
        }
    }

ដូចដែលអ្នកអាចឃើញ ក្នុងករណីបែបនេះ វាកាន់តែងាយស្រួលក្នុងការរក្សាការបង្វិលនៅខាងក្រៅ រួចប្រើ transform ជាទិសដៅ *ចុងក្រោយ*។

ការ Interpolate ជាមួយ quaternions
=================================

ការ interpolate រវាង transforms ពីរអាចត្រូវបានធ្វើប្រកបដោយប្រសិទ្ធភាពជាមួយ quaternions។ ព័ត៌មានបន្ថែមអំពីរបៀបដែល quaternions ដំណើរការអាចរកបាននៅកន្លែងផ្សេងទៀតនៅលើអ៊ីនធឺណិត។ សម្រាប់ការប្រើប្រាស់ជាក់ស្តែង វាគ្រប់គ្រាន់ហើយក្នុងការយល់ថាការប្រើប្រាស់ចម្បងរបស់ពួកវាគឺធ្វើការ interpolate តាមផ្លូវជិតបំផុត។ ឧទាហរណ៍ ប្រសិនបើអ្នកមានការបង្វិលពីរ quaternion នឹងអនុញ្ញាតឱ្យ interpolate យ៉ាងរលូនរវាងពួកវាដោយប្រើអ័ក្សជិតបំផុត។

ការបម្លែងការបង្វិលទៅជា quaternion គឺសាមញ្ញណាស់។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Convert basis to quaternion, keep in mind scale is lost
    var a = Quaternion(transform.basis)
    var b = Quaternion(transform2.basis)
    # Interpolate using spherical-linear interpolation (SLERP).
    var c = a.slerp(b,0.5) # find halfway point between a and b
    # Apply back
    transform.basis = Basis(c)

 .. code-tab:: csharp

    // Convert basis to quaternion, keep in mind scale is lost
    var a = new Quaternion(transform.Basis);
    var b = new Quaternion(transform2.Basis);
    // Interpolate using spherical-linear interpolation (SLERP).
    var c = a.Slerp(b, 0.5f); // find halfway point between a and b
    // Apply back
    transform.Basis = new Basis(c);

ឯកសារយោងប្រភេទ :ref:`class_Quaternion` មានព័ត៌មានបន្ថែមអំពីប្រភេទទិន្នន័យនេះ (វា
ក៏អាចធ្វើ transform accumulation, transform points ។ល។ ទោះបីជាវាត្រូវបានប្រើ
តិចជាងមុនក៏ដោយ)។ ប្រសិនបើអ្នក interpolate ឬអនុវត្តប្រតិបត្តិការលើ quaternions ច្រើនដង
សូមចងចាំថាពួកវាត្រូវតែត្រូវបាន normalize នៅទីបំផុត។ បើមិនដូច្នោះទេ ពួកវាក៏នឹង
ទទួលរងនូវកំហុសភាពជាក់លាក់នៃលេខផងដែរ។

Quaternions មានប្រយោជន៍នៅពេលធ្វើការ interpolate កាមេរ៉ា/ផ្លូវ/។ល។ ព្រោះលទ្ធផលនឹងតែងតែត្រឹមត្រូវ និងរលូនជានិច្ច។

Transforms គឺជាមិត្តរបស់អ្នក
----------------------------

សម្រាប់អ្នកចាប់ផ្តើមដំបូងភាគច្រើន ការស៊ាំនឹងការធ្វើការជាមួយ transforms អាចចំណាយពេលខ្លះ។ ទោះជាយ៉ាងណា នៅពេលអ្នកស៊ាំនឹងពួកវាហើយ អ្នកនឹងពេញចិត្តចំពោះភាពសាមញ្ញ និងថាមពលរបស់ពួកវា។

កុំស្ទាក់ស្ទើរក្នុងការសុំជំនួយលើប្រធានបទនេះនៅក្នុង `សហគមន៍អនឡាញ <https://godotengine.org/community>`_ ណាមួយរបស់ Godot ហើយនៅពេលអ្នកមានទំនុកចិត្តគ្រប់គ្រាន់ហើយ សូមជួយអ្នកដទៃផង!
