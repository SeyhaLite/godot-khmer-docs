.. _doc_custom_resource_format_loaders:

កម្មវិធីផ្ទុកទម្រង់ធនធានផ្ទាល់ខ្លួន (Custom resource format loaders)
====================================================================

សេចក្តីផ្តើម
------------

ResourceFormatLoader គឺជា factory interface សម្រាប់ផ្ទុក file assets។
Resources គឺជាកន្លែងផ្ទុកចម្បង។ នៅពេលដែល load ត្រូវបានហៅនៅលើ file path ដដែល
ម្តងទៀត Resource ដែលបានផ្ទុកពីមុននឹងត្រូវបានយោងទៅប្រើប្រាស់។ ជាធម្មតា
resources ដែលបានផ្ទុកត្រូវតែគ្មានស្ថានភាព (stateless)។

មគ្គុទ្ទេសក៍នេះសន្មត់ថាអ្នកអានដឹងពីរបៀបបង្កើតម៉ូឌុល C++ និងប្រភេទទិន្នន័យរបស់ Godot។
ប្រសិនបើមិនទាន់ដឹងទេ សូមយោងទៅលើមគ្គុទ្ទេសក៍នេះ៖ :ref:`doc_custom_modules_in_cpp`

ឯកសារយោង
~~~~~~~~~

- :ref:`ResourceLoader<class_resourceloader>`
- `core/io/resource_loader.cpp <https://github.com/godotengine/godot/blob/master/core/io/resource_loader.cpp>`_

ប្រើសម្រាប់អ្វី?
----------------

- ការបន្ថែមការគាំទ្រថ្មីសម្រាប់ទម្រង់ឯកសារជាច្រើន
- ទម្រង់សំឡេង (Audio formats)
- ទម្រង់វីដេអូ (Video formats)
- ម៉ូដែល Machine learning

មិនប្រើសម្រាប់អ្វី?
-------------------

- រូបភាព Raster (Raster images)

ImageFormatLoader គួរតែត្រូវបានប្រើដើម្បីផ្ទុករូបភាព។

ឯកសារយោង
~~~~~~~~~

- `core/io/image_loader.h <https://github.com/godotengine/godot/blob/master/core/io/image_loader.h>`_


ការបង្កើត ResourceFormatLoader
------------------------------

ទម្រង់ឯកសារនីមួយៗមានកន្លែងផ្ទុកទិន្នន័យមួយ និង ``ResourceFormatLoader`` មួយ។

ResourceFormatLoaders គឺជា classes ដែលត្រឡប់ទិន្នន័យមេតា (metadata) ចាំបាច់ទាំងអស់
សម្រាប់គាំទ្រ extensions ថ្មីនៅក្នុង Godot។ Class ត្រូវតែត្រឡប់ឈ្មោះទម្រង់
និង string របស់ extension។

លើសពីនេះ ResourceFormatLoaders ត្រូវតែបម្លែង file paths ទៅជា
resources ដោយប្រើអនុគមន៍ ``load``។ ដើម្បីផ្ទុក resource មួយ ``load`` ត្រូវតែ
អាន និងគ្រប់គ្រង data serialization។


.. code-block:: cpp
    :caption: resource_loader_json.h

    #pragma once

    #include "core/io/resource_loader.h"

    class ResourceFormatLoaderJson : public ResourceFormatLoader {
        GDCLASS(ResourceFormatLoaderJson, ResourceFormatLoader);
    public:
        virtual RES load(const String &p_path, const String &p_original_path, Error *r_error = NULL);
        virtual void get_recognized_extensions(List<String> *r_extensions) const;
        virtual bool handles_type(const String &p_type) const;
        virtual String get_resource_type(const String &p_path) const;
    };

.. code-block:: cpp
    :caption: resource_loader_json.cpp

    #include "resource_loader_json.h"

    #include "resource_json.h"

    RES ResourceFormatLoaderJson::load(const String &p_path, const String &p_original_path, Error *r_error) {
    Ref<JsonResource> json = memnew(JsonResource);
        if (r_error) {
            *r_error = OK;
        }
        Error err = json->load_file(p_path);
        return json;
    }

    void ResourceFormatLoaderJson::get_recognized_extensions(List<String> *r_extensions) const {
        if (!r_extensions->find("json")) {
            r_extensions->push_back("json");
        }
    }

    String ResourceFormatLoaderJson::get_resource_type(const String &p_path) const {
        return "Resource";
    }

    bool ResourceFormatLoaderJson::handles_type(const String &p_type) const {
        return ClassDB::is_parent_class(p_type, "Resource");
    }

ការបង្កើត ResourceFormatSaver
-----------------------------

ប្រសិនបើអ្នកចង់កែសម្រួល និងរក្សាទុក resource អ្នកអាចអនុវត្ត
``ResourceFormatSaver``៖

.. code-block:: cpp
    :caption: resource_saver_json.h

    #pragma once

    #include "core/io/resource_saver.h"

    class ResourceFormatSaverJson : public ResourceFormatSaver {
        GDCLASS(ResourceFormatSaverJson, ResourceFormatSaver);
    public:
        virtual Error save(const String &p_path, const RES &p_resource, uint32_t p_flags = 0);
        virtual bool recognize(const RES &p_resource) const;
        virtual void get_recognized_extensions(const RES &p_resource, List<String> *r_extensions) const;
    };

.. code-block:: cpp
    :caption: resource_saver_json.cpp

    #include "resource_saver_json.h"

    #include "resource_json.h"
    #include "scene/resources/resource_format_text.h"

    Error ResourceFormatSaverJson::save(const String &p_path, const RES &p_resource, uint32_t p_flags) {
        Ref<JsonResource> json = memnew(JsonResource);
        Error error = json->save_file(p_path, p_resource);
        return error;
    }

    bool ResourceFormatSaverJson::recognize(const RES &p_resource) const {
        return Object::cast_to<JsonResource>(*p_resource) != NULL;
    }

    void ResourceFormatSaverJson::get_recognized_extensions(const RES &p_resource, List<String> *r_extensions) const {
        if (Object::cast_to<JsonResource>(*p_resource)) {
            r_extensions->push_back("json");
        }
    }

ការបង្កើតប្រភេទទិន្នន័យផ្ទាល់ខ្លួន
----------------------------------

Godot ប្រហែលជាមិនមានប្រភេទជំនួសត្រឹមត្រូវនៅក្នុង :ref:`doc_core_types`
ឬ managed resources របស់ខ្លួនឡើយ។ Godot ត្រូវការប្រភេទទិន្នន័យដែលបានចុះបញ្ជីថ្មីមួយ
ដើម្បីយល់ពីទម្រង់ binary បន្ថែម ដូចជាម៉ូដែល machine learning ជាដើម។

នេះគឺជាឧទាហរណ៍នៃការបង្កើតប្រភេទទិន្នន័យផ្ទាល់ខ្លួន៖

.. code-block:: cpp
    :caption: resource_json.h

    #pragma once

    #include "core/io/json.h"
    #include "core/variant_parser.h"

    class JsonResource : public Resource {
        GDCLASS(JsonResource, Resource);

    protected:
        static void _bind_methods() {
            ClassDB::bind_method(D_METHOD("set_dict", "dict"), &JsonResource::set_dict);
            ClassDB::bind_method(D_METHOD("get_dict"), &JsonResource::get_dict);

            ADD_PROPERTY(PropertyInfo(Variant::DICTIONARY, "content"), "set_dict", "get_dict");
        }

    private:
        Dictionary content;

    public:
        Error load_file(const String &p_path);
        Error save_file(const String &p_path, const RES &p_resource);

        void set_dict(const Dictionary &p_dict);
        Dictionary get_dict();
    };

.. code-block:: cpp
    :caption: resource_json.cpp

    #include "resource_json.h"

    Error JsonResource::load_file(const String &p_path) {
        Error error;
        FileAccess *file = FileAccess::open(p_path, FileAccess::READ, &error);
        if (error != OK) {
            if (file) {
                file->close();
            }
            return error;
        }

        String json_string = String("");
        while (!file->eof_reached()) {
            json_string += file->get_line();
        }
        file->close();

        String error_string;
        int error_line;
        JSON json;
        Variant result;
        error = json.parse(json_string, result, error_string, error_line);
        if (error != OK) {
            file->close();
            return error;
        }

        content = Dictionary(result);
        return OK;
    }

    Error JsonResource::save_file(const String &p_path, const RES &p_resource) {
        Error error;
        FileAccess *file = FileAccess::open(p_path, FileAccess::WRITE, &error);
        if (error != OK) {
            if (file) {
                file->close();
            }
            return error;
        }

        Ref<JsonResource> json_ref = p_resource.get_ref_ptr();
        JSON json;

        file->store_string(json.print(json_ref->get_dict(), "    "));
        file->close();
        return OK;
    }

    void JsonResource::set_dict(const Dictionary &p_dict) {
        content = p_dict;
    }

    Dictionary JsonResource::get_dict() {
        return content;
    }

ចំណុចដែលត្រូវពិចារណា
~~~~~~~~~~~~~~~~~~~~

Libraries មួយចំនួនប្រហែលជាមិនកំណត់ទម្លាប់ទូទៅមួយចំនួនដូចជាការគ្រប់គ្រង IO នោះទេ។
ដូច្នេះហើយ ការបកប្រែការហៅរបស់ Godot (Godot call translations) គឺត្រូវបានទាមទារ។

ឧទាហរណ៍ ខាងក្រោមនេះគឺជាកូដសម្រាប់បកប្រែការហៅ ``FileAccess``
ទៅជា ``std::istream``។

.. code-block:: cpp

    #include "core/io/file_access.h"

    #include <istream>
    #include <streambuf>

    class GodotFileInStreamBuf : public std::streambuf {

    public:
        GodotFileInStreamBuf(FileAccess *fa) {
            _file = fa;
        }
        int underflow() {
            if (_file->eof_reached()) {
                return EOF;
            } else {
                size_t pos = _file->get_position();
                uint8_t ret = _file->get_8();
                _file->seek(pos); // Required since get_8() advances the read head.
                return ret;
            }
        }
        int uflow() {
            return _file->eof_reached() ? EOF : _file->get_8();
        }

    private:
        FileAccess *_file;
    };


ឯកសារយោង
~~~~~~~~~

- `istream <https://cplusplus.com/reference/istream/istream/>`_
- `streambuf <https://cplusplus.com/reference/streambuf/streambuf/?kw=streambuf>`_
- `core/io/file_access.h <https://github.com/godotengine/godot/blob/master/core/io/file_access.h>`_

ការចុះបញ្ជីទម្រង់ឯកសារថ្មី
---------------------------

Godot ចុះបញ្ជី ``ResourcesFormatLoader`` ជាមួយកម្មវិធីគ្រប់គ្រង ``ResourceLoader``។
កម្មវិធីគ្រប់គ្រងជ្រើសរើស loader ដែលត្រឹមត្រូវដោយស្វ័យប្រវត្តិ
នៅពេលដែល ``load`` ត្រូវបានហៅ។

.. code-block:: cpp
    :caption: register_types.h

    void register_json_types();
    void unregister_json_types();

.. code-block:: cpp
    :caption: register_types.cpp

    #include "register_types.h"

    #include "core/class_db.h"
    #include "resource_loader_json.h"
    #include "resource_saver_json.h"
    #include "resource_json.h"

    static Ref<ResourceFormatLoaderJson> json_loader;
    static Ref<ResourceFormatSaverJson> json_saver;

    void register_json_types() {
        ClassDB::register_class<JsonResource>();

        json_loader.instantiate();
        ResourceLoader::add_resource_format_loader(json_loader);

        json_saver.instantiate();
        ResourceSaver::add_resource_format_saver(json_saver);
    }

    void unregister_json_types() {
        ResourceLoader::remove_resource_format_loader(json_loader);
        json_loader.unref();

        ResourceSaver::remove_resource_format_saver(json_saver);
        json_saver.unref();
    }

ឯកសារយោង
~~~~~~~~~

- `core/io/resource_loader.cpp <https://github.com/godotengine/godot/blob/master/core/io/resource_loader.cpp>`_

ការផ្ទុកវានៅលើ GDScript
-----------------------

រក្សាទុកឯកសារមួយឈ្មោះ ``demo.json`` ដែលមានខ្លឹមសារដូចខាងក្រោម ហើយដាក់វានៅក្នុង
ថតឫស (root folder) នៃគម្រោង៖

.. code-block:: json

    {
      "savefilename": "demo.json",
      "demo": [
        "welcome",
        "to",
        "godot",
        "resource",
        "loaders"
      ]
    }

បន្ទាប់មកភ្ជាប់ស្គ្រីបខាងក្រោមទៅនឹង node ណាមួយ៖

::

    extends Node

    @onready var json_resource = load("res://demo.json")

    func _ready():
        print(json_resource.get_dict())
