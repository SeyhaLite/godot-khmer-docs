.. _doc_object_class:

ថ្នាក់ Object (Object class)
============================

.. seealso::

    ទំព័រនេះពិពណ៌នាអំពីការអនុវត្ត C++ នៃ objects នៅក្នុង Godot។
    កំពុងស្វែងរកឯកសារយោងថ្នាក់ Object មែនទេ? :ref:`សូមមើលនៅទីនេះ។ <class_Object>`

និយមន័យទូទៅ
------------

:ref:`Object <class_object>` គឺជាថ្នាក់មូលដ្ឋាន (base class) សម្រាប់អ្វីៗស្ទើរតែទាំងអស់។ ថ្នាក់ភាគច្រើននៅក្នុង Godot
ស្នងមរតកដោយផ្ទាល់ ឬដោយប្រយោលពីវា។ ការប្រកាសពួកវាគឺគ្រាន់តែប្រើ
ម៉ាក្រូតែមួយដូចនេះ៖

.. code-block:: cpp

    class CustomObject : public Object {
        GDCLASS(CustomObject, Object); // This is required to inherit from Object.
    };

Objects ភ្ជាប់មកជាមួយមុខងារដែលមានស្រាប់ជាច្រើន ដូចជា reflection និង editable properties៖

.. code-block:: cpp

    CustomObject *obj = memnew(CustomObject);
    print_line("Object class: ", obj->get_class()); // print object class

    OtherClass *obj2 = Object::cast_to<OtherClass>(obj); // Converting between classes, similar to dynamic_cast

ឯកសារយោង៖
~~~~~~~~~~~

-  `core/object/object.h <https://github.com/godotengine/godot/blob/master/core/object/object.h>`__

ការចុះឈ្មោះថ្នាក់ Object
------------------------

ថ្នាក់រងរបស់ ``Object`` ភាគច្រើនត្រូវបានចុះឈ្មោះដោយហៅ ``GDREGISTER_CLASS``។

.. code-block:: cpp

    GDREGISTER_CLASS(MyCustomClass)

នេះនឹងចុះឈ្មោះវាជាថ្នាក់សាធារណៈដែលមានឈ្មោះនៅក្នុង ``ClassDB`` ដែលនឹងអនុញ្ញាតឱ្យថ្នាក់នេះត្រូវបានបង្កើត (instantiated) ដោយ
scripts, កូដ ឬតាមរយៈ deserialization។ ចំណាំថាថ្នាក់ដែលបានចុះឈ្មោះជា ``GDREGISTER_CLASS`` គួរតែរំពឹងថានឹងត្រូវបាន
បង្កើត ឬរំដោះ (freed) ដោយស្វ័យប្រវត្តិ ឧទាហរណ៍ដោយ editor ឬប្រព័ន្ធឯកសារ។

ក្រៅពី ``GDREGISTER_CLASS`` មានរបៀបឯកជនភាពផ្សេងទៀតមួយចំនួន៖

.. code-block:: cpp

    // Registers the class publicly, but prevents automatic instantiation through ClassDB.
    GDREGISTER_VIRTUAL_CLASS(MyCustomClass);

    // Registers the class publicly, but prevents all instantiation through ClassDB.
    GDREGISTER_ABSTRACT_CLASS(MyCustomClass);

    // Registers the class in ClassDB, but marks it as private,
    // such that it is not visible to scripts or extensions.
    // This is the same as not registering the class explicitly at all
    // - in this case, the class is registered as internal automatically
    // when it is first constructed.
    GDREGISTER_INTERNAL_CLASS(MyCustomClass);

    // Registers the class such that it is only available at runtime (but not in the editor).
    GDREGISTER_RUNTIME_CLASS(MyCustomClass);

វាក៏អាចប្រើ ``GDSOFTCLASS(MyCustomClass, SuperClass)`` ជំនួសឱ្យ ``GDCLASS(MyCustomClass, SuperClass)`` ផងដែរ។
ថ្នាក់ដែលកំណត់តាមវិធីនេះមិនត្រូវបានចុះឈ្មោះនៅក្នុង ``ClassDB`` ទាល់តែសោះ។ វិធីនេះជួនកាលត្រូវបានប្រើសម្រាប់ថ្នាក់រងដែលជាក់លាក់ចំពោះវេទិកា (platform-specific subclasses)។

ការចុះឈ្មោះ bindings
~~~~~~~~~~~~~~~~~~~~

ថ្នាក់ដែលទាញយកពី Object អាច override អនុគមន៍ static
``static void _bind_methods()``។ នៅពេលថ្នាក់ត្រូវបានចុះឈ្មោះ អនុគមន៍ static នេះ
ត្រូវបានហៅដើម្បីចុះឈ្មោះរាល់វិធីសាស្ត្រ object,
properties, constants ។ល។ វាត្រូវបានហៅតែម្តងគត់។

នៅខាងក្នុង ``_bind_methods`` មានរឿងមួយចំនួនដែលអាចធ្វើបាន។
ការចុះឈ្មោះអនុគមន៍គឺជារឿងមួយ៖

.. code-block:: cpp

    ClassDB::bind_method(D_METHOD("methodname", "arg1name", "arg2name", "arg3name"), &MyCustomType::method);

តម្លៃលំនាំដើមសម្រាប់ arguments អាចត្រូវបានបញ្ជូនជាប៉ារ៉ាម៉ែត្រនៅខាងចុង៖

.. code-block:: cpp

    ClassDB::bind_method(D_METHOD("methodname", "arg1name", "arg2name", "arg3name"), &MyCustomType::method, DEFVAL(-1), DEFVAL(-2)); // Default values for arg2name (-1) and arg3name (-2).

តម្លៃលំនាំដើមត្រូវតែផ្តល់តាមលំដាប់ដូចគ្នាទៅនឹងការប្រកាសរបស់ពួកវា
ដោយរំលង arguments ដែលចាំបាច់ ហើយបន្ទាប់មកផ្តល់តម្លៃលំនាំដើមសម្រាប់ arguments ជាជម្រើស។
វិធីនេះត្រូវគ្នានឹងវាក្យសម្ព័ន្ធសម្រាប់ប្រកាសវិធីសាស្ត្រនៅក្នុង C++។

``D_METHOD`` គឺជាម៉ាក្រូដែលបម្លែង "methodname" ទៅជា StringName សម្រាប់ប្រសិទ្ធភាពខ្ពស់ជាងមុន។
ឈ្មោះ Argument ត្រូវបានប្រើសម្រាប់ introspection ប៉ុន្តែនៅពេល
compile នៅលើ release ម៉ាក្រូនេះមិនអើពើពួកវាទេ ដូច្នេះខ្សែអក្សរមិនត្រូវបានប្រើ
និងត្រូវបាន optimize ចោល។

សូមពិនិត្យមើល ``_bind_methods`` របស់ Control ឬ Object សម្រាប់ឧទាហរណ៍បន្ថែម។

ប្រសិនបើគ្រាន់តែបន្ថែមម៉ូឌុល និងមុខងារដែលមិនរំពឹងថានឹងត្រូវបាន
ចងក្រងជាឯកសារយ៉ាងលម្អិតទេ ម៉ាក្រូ ``D_METHOD()`` អាចត្រូវបានរំលងដោយសុវត្ថិភាព ហើយ
ខ្សែអក្សរដែលបញ្ជូនឈ្មោះអាចត្រូវបានបញ្ជូនដើម្បីឱ្យខ្លី។

ឯកសារយោង៖
^^^^^^^^^^^

-  `core/object/class_db.h <https://github.com/godotengine/godot/blob/master/core/object/class_db.h>`__

ថេរ (Constants)
~~~~~~~~~~~~~~~~

ជាញឹកញាប់ថ្នាក់មាន enums ដូចជា៖

.. code-block:: cpp

    enum SomeMode {
       MODE_FIRST,
       MODE_SECOND
    };

ដើម្បីឱ្យវាដំណើរការនៅពេល bind ទៅនឹងវិធីសាស្ត្រ enum ត្រូវតែត្រូវបានប្រកាសថា
អាចបម្លែងទៅជា int បាន។ ម៉ាក្រូមួយត្រូវបានផ្តល់ជូនដើម្បីជួយក្នុងរឿងនេះ៖

.. code-block:: cpp

    VARIANT_ENUM_CAST(MyClass::SomeMode); // now functions that take SomeMode can be bound.

ថេរ (constants) ក៏អាចត្រូវបាន bind នៅខាងក្នុង ``_bind_methods`` ដោយប្រើ៖

.. code-block:: cpp

    BIND_CONSTANT(MODE_FIRST);
    BIND_CONSTANT(MODE_SECOND);

លក្ខណសម្បត្តិ (Properties - set/get)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Objects នាំចេញ properties; properties មានប្រយោជន៍សម្រាប់កិច្ចការដូចខាងក្រោម៖

-  ធ្វើ serialize និង deserialize object។
-  បង្កើតបញ្ជីតម្លៃដែលអាចកែសម្រួលបានសម្រាប់ថ្នាក់ដែលទាញយកពី Object។

ជាធម្មតា Properties ត្រូវបានកំណត់ដោយថ្នាក់ PropertyInfo() និង
បង្កើតឡើងដូចខាងក្រោម៖

.. code-block:: cpp

    PropertyInfo(type, name, hint, hint_string, usage_flags)

ឧទាហរណ៍៖

.. code-block:: cpp

    PropertyInfo(Variant::INT, "amount", PROPERTY_HINT_RANGE, "0,49,1", PROPERTY_USAGE_EDITOR)

នេះគឺជា integer property ដែលមានឈ្មោះថា "amount"។ hint គឺជាជួរ (range) ហើយជួរនោះ
គឺចាប់ពី 0 ដល់ 49 ដោយកើនម្តង 1 (ចំនួនគត់)។ វាអាចប្រើបានតែសម្រាប់ editor ប៉ុណ្ណោះ
(កែសម្រួលតម្លៃដោយមើលឃើញ) ប៉ុន្តែនឹងមិនត្រូវបាន serialize ទេ។

ឧទាហរណ៍មួយទៀត៖

.. code-block:: cpp

    PropertyInfo(Variant::STRING, "modes", PROPERTY_HINT_ENUM, "Enabled,Disabled,Turbo")

នេះគឺជា string property ដែលអាចទទួលយកខ្សែអក្សរណាមួយបាន ប៉ុន្តែ editor នឹងអនុញ្ញាតតែ
តម្លៃ hint ដែលបានកំណត់ប៉ុណ្ណោះ។ ដោយសារគ្មាន usage flags ត្រូវបានបញ្ជាក់
តម្លៃលំនាំដើមគឺ PROPERTY_USAGE_STORAGE និង PROPERTY_USAGE_EDITOR។

មាន hints និង usage flags ជាច្រើនទៀតនៅក្នុង object.h សូមពិនិត្យមើលពួកវា។

Properties ក៏អាចដំណើរការដូច C# properties និងអាចចូលប្រើពី script
ដោយប្រើ indexing ប៉ុន្តែការប្រើប្រាស់នេះជាទូទៅមិនត្រូវបានលើកទឹកចិត្តទេ ព្រោះការប្រើ
អនុគមន៍ត្រូវបានពេញចិត្តជាងដើម្បីភាពងាយស្រួលអាន។ Properties ជាច្រើនក៏ត្រូវបាន bind
ជាមួយប្រភេទ (categories) ដូចជា "animation/frame" ដែលធ្វើឱ្យ indexing
មិនអាចទៅរួចដែរ លុះត្រាតែប្រើ operator []។

ពី ``_bind_methods()`` properties អាចត្រូវបានបង្កើត និង bind ដរាបណាមាន
អនុគមន៍ set/get។ ឧទាហរណ៍៖

.. code-block:: cpp

    ADD_PROPERTY(PropertyInfo(Variant::INT, "amount"), "set_amount", "get_amount")

នេះបង្កើត property ដោយប្រើ setter និង getter។

.. _doc_binding_properties_using_set_get_property_list:

ការ bind properties ដោយប្រើ ``_set``/``_get``/``_get_property_list``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

វិធីសាស្ត្របន្ថែមនៃការបង្កើត properties មាននៅពេលដែលត្រូវការភាពបត់បែនបន្ថែមទៀត
(ឧ. ការបន្ថែម ឬដក properties ចេញតាមបរិបទ)។

អនុគមន៍ខាងក្រោមអាចត្រូវបាន override នៅក្នុងថ្នាក់ដែលទាញយកពី Object;
ពួកវាមិនមែនជា virtual ទេ កុំធ្វើឱ្យពួកវាទៅជា virtual ឱ្យសោះ; ពួកវាត្រូវបានហៅសម្រាប់
រាល់ override ហើយអនុគមន៍មុនៗមិនត្រូវបានបដិសេធទេ (multilevel
call)។

.. code-block:: cpp

    protected:
         void _get_property_list(List<PropertyInfo> *r_props) const;      // return list of properties
         bool _get(const StringName &p_property, Variant &r_value) const; // return true if property was found
         bool _set(const StringName &p_property, const Variant &p_value); // return true if property was found

វិធីនេះក៏មានប្រសិទ្ធភាពតិចជាងបន្តិចដែរ ព្រោះ ``p_property`` ត្រូវតែត្រូវបាន
ប្រៀបធៀបទៅនឹងឈ្មោះដែលចង់បានតាមលំដាប់លំដោយ។


សញ្ញា (Signals)
~~~~~~~~~~~~~~~

Objects អាចមានសំណុំនៃ signals ដែលបានកំណត់ (ស្រដៀងទៅនឹង Delegates នៅក្នុងភាសា
ផ្សេងទៀត)។ ឧទាហរណ៍នេះបង្ហាញពីរបៀបភ្ជាប់ទៅកាន់ពួកវា៖

.. code-block:: cpp

    // This is the function signature:
    //
    // Error connect(const StringName &p_signal, const Callable &p_callable, uint32_t p_flags = 0)
    //
    // For example:
    obj->connect("signal_name_here", callable_mp(this, &MyCustomType::method), CONNECT_DEFERRED);

``callable_mp`` គឺជាម៉ាក្រូដើម្បីបង្កើត callable function pointer ផ្ទាល់ខ្លួនទៅកាន់ member functions។
សម្រាប់តម្លៃនៃ ``p_flags`` សូមមើល :ref:`ConnectFlags <enum_Object_ConnectFlags>`។

ការបន្ថែម signals ទៅក្នុងថ្នាក់មួយត្រូវបានធ្វើនៅក្នុង ``_bind_methods`` ដោយប្រើ
ម៉ាក្រូ ``ADD_SIGNAL`` ឧទាហរណ៍៖

.. code-block:: cpp

    ADD_SIGNAL(MethodInfo("been_killed"))

ភាពជាម្ចាស់ Object និងការ casting
---------------------------------

Objects ត្រូវបានបែងចែកអង្គចងចាំនៅលើ heap។ មានគំរូភាពជាម្ចាស់ (ownership models) ពីរផ្សេងគ្នា៖

- Objects ដែលទាញយកពី ``RefCounted`` ត្រូវបានគ្រប់គ្រងដោយការរាប់ reference (reference counted)។
- Objects ផ្សេងទៀតទាំងអស់ត្រូវបានគ្រប់គ្រងអង្គចងចាំដោយដៃ (manually memory managed)។

គំរូភាពជាម្ចាស់ទាំងពីរនេះមានភាពខុសគ្នាជាមូលដ្ឋាន។ សូមយោងទៅផ្នែកសម្រាប់គំរូនីមួយៗដើម្បីស្វែងយល់ពីរបៀប
បង្កើត រក្សាទុក និងរំដោះ object។

នៅពេលអ្នកមិនដឹងថា object ដែលបានបញ្ជូនមកអ្នក (តាមរយៈ ``Object *``) គឺជា ``RefCounted`` ឬអត់ ហើយអ្នកត្រូវការរក្សាទុកវា
អ្នកគួរតែរក្សាទុក ``ObjectID`` របស់វា ជាជាងរក្សាទុក pointer (ដូចបានពន្យល់ខាងក្រោម នៅក្នុងផ្នែកការគ្រប់គ្រងអង្គចងចាំដោយដៃ)។

នៅពេល object មួយត្រូវបានបញ្ជូនមកអ្នកតាមរយៈ :ref:`Variant<class_Variant>` ជាពិសេសនៅពេលប្រើ deferred callbacks វា
អាចទៅរួចដែលថា ``Object *`` ដែលនៅខាងក្នុងត្រូវបានរំដោះរួចទៅហើយនៅពេលអនុគមន៍របស់អ្នកដំណើរការ។
ជំនួសឱ្យការបម្លែងដោយផ្ទាល់ទៅជា ``Object *`` អ្នកគួរប្រើ ``get_validated_object``៖

.. code-block:: cpp

    void do_something(Variant p_variant) {
        Object *object = p_variant.get_validated_object();
        ERR_FAIL_NULL(object);
    }

ការគ្រប់គ្រងអង្គចងចាំដោយដៃ
~~~~~~~~~~~~~~~~~~~~~~~~~~

Objects ដែលគ្រប់គ្រងអង្គចងចាំដោយដៃត្រូវបានបង្កើតដោយប្រើ ``memnew`` និងរំដោះដោយប្រើ ``memdelete``៖

.. code-block:: cpp

    Node *node = memnew(Node);
    // ...
    memdelete(node);
    node = nullptr;

នៅពេលអ្នកមិនមែនជាម្ចាស់តែម្នាក់គត់របស់ object ការរក្សាទុក pointer ទៅកាន់វាគឺមានគ្រោះថ្នាក់៖ Object អាចត្រូវបាន
រំដោះនៅពេលណាក៏បានតាមរយៈ references ផ្សេងទៀតទៅកាន់វា ដែលធ្វើឱ្យ pointer របស់អ្នកក្លាយជា dangling pointer ហើយទីបំផុតនឹងបណ្តាលឱ្យ
គាំងកម្មវិធី (crash)។

នៅពេលរក្សាទុក objects ដែលអ្នកមិនមែនជាម្ចាស់តែម្នាក់គត់ អ្នកគួរតែរក្សាទុក ``ObjectID`` របស់វាជាជាង pointer៖

.. code-block:: cpp

    Node *node = memnew(Node);
    ObjectID node_id = node.get_instance_id();
    // ...
    Object *maybe_node = ObjectDB::get_instance(node_id);
    ERR_FAIL_NULL(maybe_node); // The node may have been freed between calls.

ការគ្រប់គ្រងអង្គចងចាំ ``RefCounted``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ថ្នាក់រងរបស់ :ref:`RefCounted <class_RefCounted>` ត្រូវបានគ្រប់គ្រងអង្គចងចាំដោយប្រើ
`ន័យនៃការរាប់ reference (reference counting semantics) <https://en.wikipedia.org/wiki/Reference_counting>`__។

ពួកវាត្រូវបានបង្កើតដោយប្រើ ``memnew`` ហើយគួរតែត្រូវបានរក្សាទុកនៅក្នុង ``Ref`` instances។ នៅពេល ``Ref`` instance ចុងក្រោយត្រូវបាន
ទម្លាក់ចោល object នឹងបំផ្លាញខ្លួនឯងដោយស្វ័យប្រវត្តិ។

.. code-block:: cpp

    class MyRefCounted: public RefCounted {
        GDCLASS(MyRefCounted, RefCounted);
    };

    Ref<MyRefCounted> my_ref = memnew(MyRefCounted);
    // ...
    // Ref holds shared ownership over the object, so the object
    // will not be freed. As long as you have a valid, non-null
    // Ref, it can be safely assumed the object is still valid.
    my_ref->get_class_name();

អ្នកមិនគួរហៅ ``memdelete`` សម្រាប់ថ្នាក់រង ``RefCounted`` ឡើយ ព្រោះអាចមានម្ចាស់ផ្សេងទៀតនៃវា។

អ្នកក៏មិនគួររក្សាទុកថ្នាក់រង ``RefCounted`` ដោយប្រើ raw pointers ដែរ ឧទាហរណ៍
``RefCounted *object = memnew(RefCounted)``។ វិធីនេះមិនមានសុវត្ថិភាពទេ ព្រោះម្ចាស់ផ្សេងទៀតអាចបំផ្លាញ object នោះ ដែលបន្សល់ទុកឱ្យអ្នក
នូវ dangling pointer ហើយទីបំផុតនឹងបណ្តាលឱ្យគាំងកម្មវិធី។

ឯកសារយោង៖
^^^^^^^^^^^

-  `core/object/ref_counted.h <https://github.com/godotengine/godot/blob/master/core/object/ref_counted.h>`__

ការធ្វើ Dynamic casting
~~~~~~~~~~~~~~~~~~~~~~~

Godot ផ្តល់នូវ dynamic casting រវាងថ្នាក់ដែលទាញយកពី Object ឧទាហរណ៍៖

.. code-block:: cpp

    void some_func(Object *p_object) {
         Button *button = Object::cast_to<Button>(p_object);
    }

ប្រសិនបើការ cast បរាជ័យ តម្លៃ ``nullptr`` ត្រូវបានត្រឡប់។ វិធីនេះដំណើរការដូចគ្នាទៅនឹង ``dynamic_cast`` ប៉ុន្តែមិនប្រើ
`C++ RTTI <https://en.wikipedia.org/wiki/Run-time_type_information>`__ ទេ។

ការជូនដំណឹង (Notifications)
---------------------------

Objects ទាំងអស់នៅក្នុង Godot មានវិធីសាស្ត្រ :ref:`_notification <class_Object_private_method__notification>`
ដែលអនុញ្ញាតឱ្យពួកវាឆ្លើយតបទៅនឹង engine-level callbacks ដែលអាចទាក់ទងនឹងវា។
ព័ត៌មានបន្ថែមអាចរកបាននៅលើទំព័រ :ref:`doc_godot_notifications`។


ធនធាន (Resources)
-----------------

:ref:`Resource <class_resource>` ស្នងមរតកពី RefCounted ដូច្នេះ resources ទាំងអស់
គឺត្រូវបានរាប់ reference (reference counted)។ Resources អាចមានផ្លូវ (path) ជាជម្រើស ដែល
យោងទៅលើឯកសារនៅលើថាស។ នេះអាចត្រូវបានកំណត់ដោយ ``resource.set_path(path)``
ទោះបីជាជាធម្មតាវាត្រូវបានធ្វើដោយ resource loader ក៏ដោយ។ គ្មាន resources ពីរផ្សេងគ្នាណា
អាចមានផ្លូវដូចគ្នាបានទេ ការព្យាយាមធ្វើដូច្នេះនឹងបណ្តាលឱ្យមានកំហុស។

Resources ដែលគ្មានផ្លូវក៏អាចប្រើបានដែរ។

ឯកសារយោង៖
~~~~~~~~~~~

-  `core/io/resource.h <https://github.com/godotengine/godot/blob/master/core/io/resource.h>`__

ការផ្ទុកធនធាន (Resource loading)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Resources អាចត្រូវបានផ្ទុកជាមួយ ResourceLoader API ដូចនេះ៖

.. code-block:: cpp

    Ref<Resource> res = ResourceLoader::load("res://someresource.res")

ប្រសិនបើ reference ទៅកាន់ resource នោះត្រូវបានផ្ទុកពីមុន ហើយមាននៅក្នុង
អង្គចងចាំ :ref:`ResourceLoader <class_ResourceLoader>` នឹងត្រឡប់ reference នោះ។ នេះមានន័យថា
អាចមាន resource តែមួយគត់ដែលបានផ្ទុកពីឯកសារដែលបានយោងនៅលើថាសនៅ
ពេលតែមួយ។

ឯកសារយោង៖
^^^^^^^^^^^

-  `core/io/resource_loader.h <https://github.com/godotengine/godot/blob/master/core/io/resource_loader.h>`__

ការរក្សាទុកធនធាន (Resource saving)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការរក្សាទុក resource អាចត្រូវបានធ្វើជាមួយ resource saver API៖

.. code-block:: cpp

    ResourceSaver::save("res://someresource.res", instance)

instance នឹងត្រូវបានរក្សាទុក ហើយ sub resources ដែលមានផ្លូវទៅកាន់ឯកសារនឹង
ត្រូវបានរក្សាទុកជា reference ទៅកាន់ resource នោះ។ Sub resources ដែលគ្មានផ្លូវនឹង
ត្រូវបានភ្ជាប់ជាមួយ resource ដែលបានរក្សាទុក ហើយត្រូវបានផ្តល់ sub-IDs ដូចជា
``res://someresource.res::1``។ វិធីនេះក៏ជួយ cache ពួកវានៅពេលផ្ទុកផងដែរ។

ឯកសារយោង៖
^^^^^^^^^^^

-  `core/io/resource_saver.h <https://github.com/godotengine/godot/blob/master/core/io/resource_saver.h>`__
