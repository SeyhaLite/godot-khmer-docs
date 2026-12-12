.. _doc_http_request_class:

ការធ្វើសំណើ HTTP
================

ហេតុអ្វីត្រូវប្រើ HTTP?
-----------------------

`សំណើ HTTP (HTTP requests) <https://developer.mozilla.org/en-US/docs/Web/HTTP>`_ មានប្រយោជន៍
សម្រាប់ទំនាក់ទំនងជាមួយ web servers និងកម្មវិធីផ្សេងទៀតដែលមិនមែនជា Godot។

បើប្រៀបធៀបទៅនឹងមុខងារបណ្តាញផ្សេងទៀតរបស់ Godot (ដូចជា
:ref:`High-level multiplayer <doc_high_level_multiplayer>`)
សំណើ HTTP មានបន្ទុកបន្ថែម (overhead) ច្រើនជាង ហើយត្រូវការពេលយូរជាងដើម្បីចាប់ផ្តើម
ដូច្នេះពួកវាមិនសមរម្យសម្រាប់ការទំនាក់ទំនងក្នុងពេលជាក់ស្តែង (real-time) ទេ ហើយក៏មិនល្អសម្រាប់ការផ្ញើ
ការអាប់ដេតតូចៗជាច្រើនដូចដែលជារឿងធម្មតាសម្រាប់ការលេងហ្គេម multiplayer ដែរ។

ទោះជាយ៉ាងណាក៏ដោយ HTTP ផ្តល់នូវអន្តរប្រតិបត្តិការ (interoperability) ជាមួយធនធាន web ខាងក្រៅ
ហើយល្អឥតខ្ចោះសម្រាប់ការផ្ញើ និងទទួលទិន្នន័យចំនួនច្រើន ឧទាហរណ៍ដើម្បីផ្ទេរឯកសារដូចជា game assets។ បន្ទាប់មក assets ទាំងនេះអាច
ត្រូវបានផ្ទុកដោយប្រើ
:ref:`ការផ្ទុក និងរក្សាទុកឯកសារក្នុងពេលដំណើរការ <doc_runtime_loading_and_saving>`។

ដូច្នេះ HTTP អាចមានប្រយោជន៍សម្រាប់ប្រព័ន្ធចូលគណនី (login system) របស់ហ្គេមអ្នក, កម្មវិធីរុករក lobby,
ដើម្បីទាញយកព័ត៌មានមួយចំនួនពី web ឬដើម្បីទាញយក game assets។

សំណើ HTTP នៅក្នុង Godot
-----------------------

Node :ref:`HTTPRequest <class_HTTPRequest>` គឺជាវិធីងាយស្រួលបំផុតដើម្បីធ្វើសំណើ HTTP នៅក្នុង Godot។
វាត្រូវបានគាំទ្រនៅពីក្រោយដោយ :ref:`HTTPClient <class_HTTPClient>` ដែលមានកម្រិតទាបជាង
ដែលមេរៀនណែនាំសម្រាប់វាមាននៅ :ref:`ទីនេះ <doc_http_client_class>`។

សម្រាប់ឧទាហរណ៍នេះ យើងនឹងធ្វើសំណើ HTTP ទៅកាន់ GitHub ដើម្បីទាញយកឈ្មោះ
នៃការចេញផ្សាយ (release) ចុងក្រោយបំផុតរបស់ Godot។

.. warning::

    នៅពេល export ទៅកាន់ **Android** ត្រូវប្រាកដថាបានបើកសិទ្ធិ **Internet**
    នៅក្នុង Android export preset មុនពេល export គម្រោង ឬ
    ប្រើប្រាស់ one-click deploy។ បើមិនដូច្នោះទេ ការទំនាក់ទំនងបណ្តាញគ្រប់ប្រភេទនឹងត្រូវបាន
    រារាំងដោយប្រព័ន្ធប្រតិបត្តិការ Android។

ការរៀបចំឈុត (scene)
--------------------

បង្កើតឈុតទទេថ្មីមួយ បន្ថែម root :ref:`Node <class_Node>` មួយ ហើយបន្ថែមស្គ្រីបទៅវា។
បន្ទាប់មកបន្ថែម node :ref:`HTTPRequest <class_HTTPRequest>` ជាកូន (child) របស់វា។

.. image:: img/rest_api_scene.webp

ការសរសេរស្គ្រីបសម្រាប់សំណើ
--------------------------

នៅពេលគម្រោងត្រូវបានចាប់ផ្តើម (ដូច្នេះនៅក្នុង ``_ready()``) យើងនឹងផ្ញើសំណើ HTTP មួយ
ទៅកាន់ Github ដោយប្រើ node :ref:`HTTPRequest <class_HTTPRequest>` របស់យើង
ហើយនៅពេលដែលសំណើត្រូវបានបញ្ចប់ យើងនឹងបំបែក (parse) ទិន្នន័យ JSON ដែលត្រឡប់មកវិញ
រកមើលវាល ``name`` ហើយបោះពុម្ពវាទៅកាន់ console។

.. tabs::

    .. code-tab:: gdscript GDScript

        extends Node

        func _ready():
            $HTTPRequest.request_completed.connect(_on_request_completed)
            $HTTPRequest.request("https://api.github.com/repos/godotengine/godot/releases/latest")

        func _on_request_completed(result, response_code, headers, body):
            var json = JSON.parse_string(body.get_string_from_utf8())
            print(json["name"])

    .. code-tab:: csharp

        using Godot;
        using System.Text;

        public partial class MyNode : Node
        {
            public override void _Ready()
            {
                HttpRequest httpRequest = GetNode<HttpRequest>("HTTPRequest");
                httpRequest.RequestCompleted += OnRequestCompleted;
                httpRequest.Request("https://api.github.com/repos/godotengine/godot/releases/latest");
            }

            private void OnRequestCompleted(long result, long responseCode, string[] headers, byte[] body)
            {
                Godot.Collections.Dictionary json = Json.ParseString(Encoding.UTF8.GetString(body)).AsGodotDictionary();
                GD.Print(json["name"]);
            }
        }

រក្សាទុកស្គ្រីប និងឈុត ហើយដំណើរការគម្រោង។
ឈ្មោះនៃការចេញផ្សាយ Godot ថ្មីបំផុតនៅលើ Github គួរតែត្រូវបានបោះពុម្ពទៅកាន់ output log។
សម្រាប់ព័ត៌មានបន្ថែមអំពីការបំបែក JSON សូមមើលឯកសារយោងថ្នាក់សម្រាប់ :ref:`JSON <class_JSON>`។

សូមចំណាំថាអ្នកប្រហែលជាចង់ពិនិត្យមើលថាតើ ``result`` ស្មើនឹង ``RESULT_SUCCESS`` ដែរឬទេ
និងថាតើមានកំហុសក្នុងការបំបែក JSON កើតឡើងដែរឬទេ សូមមើលឯកសារយោងថ្នាក់ JSON និង
:ref:`HTTPRequest <class_HTTPRequest>` សម្រាប់ព័ត៌មានបន្ថែម។

អ្នកត្រូវរង់ចាំឱ្យសំណើមួយបញ្ចប់សិន មុនពេលផ្ញើសំណើមួយទៀត។
ការធ្វើសំណើច្រើនក្នុងពេលតែមួយតម្រូវឱ្យអ្នកមាន node មួយសម្រាប់សំណើនីមួយៗ។
យុទ្ធសាស្ត្រទូទៅមួយគឺត្រូវបង្កើត និងលុប nodes HTTPRequest នៅពេលដំណើរការ (runtime) តាមការចាំបាច់។

ការផ្ញើទិន្នន័យទៅកាន់ server
-----------------------------

រហូតមកដល់ពេលនេះ យើងបានកំណត់ខ្លួនយើងត្រឹមតែការស្នើសុំទិន្នន័យពី server ប៉ុណ្ណោះ។
ប៉ុន្តែចុះប្រសិនបើអ្នកត្រូវការផ្ញើទិន្នន័យទៅកាន់ server? នេះគឺជាវិធីទូទៅមួយដើម្បីធ្វើវា៖

.. tabs::

    .. code-tab:: gdscript GDScript

        var json = JSON.stringify(data_to_send)
        var headers = ["Content-Type: application/json"]
        $HTTPRequest.request(url, headers, HTTPClient.METHOD_POST, json)

    .. code-tab:: csharp

        string json = Json.Stringify(dataToSend);
        string[] headers = ["Content-Type: application/json"];
        HttpRequest httpRequest = GetNode<HttpRequest>("HTTPRequest");
        httpRequest.Request(url, headers, HttpClient.Method.Post, json);

ការកំណត់ HTTP headers ផ្ទាល់ខ្លួន
----------------------------------

ជាការពិតណាស់ អ្នកក៏អាចកំណត់ HTTP headers ផ្ទាល់ខ្លួនផងដែរ។ ទាំងនេះត្រូវបានផ្តល់ជាអារេនៃខ្សែអក្សរ (string array)
ដោយខ្សែអក្សរនីមួយៗមាន header ក្នុងទម្រង់ ``"header: value"``។
ឧទាហរណ៍ ដើម្បីកំណត់ user agent ផ្ទាល់ខ្លួន (header HTTP ``User-Agent``) អ្នកអាចប្រើដូចខាងក្រោម៖

.. tabs::

    .. code-tab:: gdscript GDScript

        $HTTPRequest.request("https://api.github.com/repos/godotengine/godot/releases/latest", ["User-Agent: YourCustomUserAgent"])

    .. code-tab:: csharp

        HttpRequest httpRequest = GetNode<HttpRequest>("HTTPRequest");
        httpRequest.Request("https://api.github.com/repos/godotengine/godot/releases/latest", ["User-Agent: YourCustomUserAgent"]);

.. danger::

    ត្រូវដឹងថាមាននរណាម្នាក់អាចវិភាគ និង decompile កម្មវិធីដែលបានចេញផ្សាយរបស់អ្នក ហើយ
    ដូច្នេះអាចទទួលបានសិទ្ធិចូលប្រើព័ត៌មានផ្ទៀងផ្ទាត់ដែលបានបង្កប់ណាមួយដូចជា tokens, usernames, ឬ passwords។
    នោះមានន័យថា ជាធម្មតាមិនមែនជាគំនិតល្អទេក្នុងការបង្កប់របស់ដូចជា
    ព័ត៌មានសម្ងាត់ចូលប្រើមូលដ្ឋានទិន្នន័យ (database access credentials) នៅខាងក្នុងហ្គេមរបស់អ្នក។
    ជៀសវាងការផ្តល់ព័ត៌មានដែលមានប្រយោជន៍ដល់អ្នកវាយប្រហារនៅពេលណាដែលអាចធ្វើទៅបាន។
