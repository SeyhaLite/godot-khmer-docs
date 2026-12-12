.. _doc_saving_games:

ការរក្សាទុកហ្គេម
================

សេចក្តីផ្តើម
------------

ការរក្សាទុកហ្គេមអាចមានភាពស្មុគស្មាញ។ ឧទាហរណ៍ វាអាចជាការចង់បានក្នុងការ
រក្សាទុកព័ត៌មានពីវត្ថុ (objects) ច្រើននៅទូទាំងកម្រិត (levels) ច្រើន។
ប្រព័ន្ធរក្សាទុកហ្គេមកម្រិតខ្ពស់គួរតែអនុញ្ញាតឲ្យមានព័ត៌មានបន្ថែមអំពី
ចំនួនវត្ថុណាមួយ។ នេះនឹងអនុញ្ញាតឲ្យមុខងាររក្សាទុកអាច
ពង្រីកបាននៅពេលហ្គេមកាន់តែស្មុគស្មាញ។

.. note::

    ប្រសិនបើអ្នកកំពុងស្វែងរកការរក្សាទុកការកំណត់របស់អ្នកប្រើប្រាស់ អ្នកអាចប្រើ
    ថ្នាក់ :ref:`class_ConfigFile` សម្រាប់គោលបំណងនេះ។

.. seealso::

    អ្នកអាចមើលពីរបៀបដែលការរក្សាទុក និងការផ្ទុកដំណើរការជាក់ស្តែងដោយប្រើ
    `គម្រោងគំរូ Saving and Loading (Serialization) <https://github.com/godotengine/godot-demo-projects/blob/master/loading/serialization>`__។

កំណត់អត្តសញ្ញាណវត្ថុអចិន្ត្រៃយ៍
--------------------------------

ដំបូង យើងគួរកំណត់អត្តសញ្ញាណវត្ថុណាដែលយើងចង់រក្សាទុករវាងវគ្គលេងហ្គេម
និងព័ត៌មានអ្វីដែលយើងចង់រក្សាទុកពីវត្ថុទាំងនោះ។ សម្រាប់
មេរៀននេះ យើងនឹងប្រើក្រុម (groups) ដើម្បីសម្គាល់ និងគ្រប់គ្រងវត្ថុដែលត្រូវរក្សាទុក
ប៉ុន្តែវិធីសាស្ត្រផ្សេងទៀតក៏ពិតជាអាចធ្វើទៅបានដែរ។

យើងនឹងចាប់ផ្តើមដោយបន្ថែមវត្ថុដែលយើងចង់រក្សាទុកទៅក្នុងក្រុម "Persist"។ យើងអាច
ធ្វើដូចនេះតាមរយៈ GUI ឬស្គ្រីប។ ចូរយើងបន្ថែម nodes ដែលពាក់ព័ន្ធដោយប្រើ GUI៖

.. image:: img/groups.webp

នៅពេលរួចរាល់ នៅពេលយើងត្រូវការរក្សាទុកហ្គេម យើងអាចទាញយកវត្ថុទាំងអស់
ដើម្បីរក្សាទុកពួកវា ហើយប្រាប់ពួកវាទាំងអស់ឲ្យរក្សាទុកជាមួយស្គ្រីបនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var save_nodes = get_tree().get_nodes_in_group("Persist")
    for node in save_nodes:
        # Now, we can call our save function on each node.

 .. code-tab:: csharp

    var saveNodes = GetTree().GetNodesInGroup("Persist");
    foreach (Node saveNode in saveNodes)
    {
        // Now, we can call our save function on each node.
    }


ការបម្លែងជាទម្រង់រក្សាទុក (Serializing)
----------------------------------------

ជំហានបន្ទាប់គឺការបម្លែងទិន្នន័យ (serialize)។ នេះធ្វើឲ្យវាកាន់តែងាយស្រួលក្នុងការ
អានពី និងរក្សាទុកទៅក្នុងថាស។ ក្នុងករណីនេះ យើងសន្មត់ថាសមាជិកនីមួយៗនៃ
ក្រុម Persist គឺជា node ដែលបានបង្កើត (instantiated) ហើយដូច្នេះវាមានផ្លូវ (path)។ GDScript
មានថ្នាក់ជំនួយ :ref:`JSON<class_json>` ដើម្បីបម្លែងរវាង dictionary និង string។
Node របស់យើងត្រូវមានមុខងារ save ដែលត្រឡប់ទិន្នន័យនេះ។
មុខងារ save នឹងមានរូបរាងដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func save():
        var save_dict = {
            "filename" : get_scene_file_path(),
            "parent" : get_parent().get_path(),
            "pos_x" : position.x, # Vector2 is not supported by JSON
            "pos_y" : position.y,
            "attack" : attack,
            "defense" : defense,
            "current_health" : current_health,
            "max_health" : max_health,
            "damage" : damage,
            "regen" : regen,
            "experience" : experience,
            "tnl" : tnl,
            "level" : level,
            "attack_growth" : attack_growth,
            "defense_growth" : defense_growth,
            "health_growth" : health_growth,
            "is_alive" : is_alive,
            "last_attack" : last_attack
        }
        return save_dict

 .. code-tab:: csharp

    public Godot.Collections.Dictionary<string, Variant> Save()
    {
        return new Godot.Collections.Dictionary<string, Variant>()
        {
            { "Filename", SceneFilePath },
            { "Parent", GetParent().GetPath() },
            { "PosX", Position.X }, // Vector2 is not supported by JSON
            { "PosY", Position.Y },
            { "Attack", Attack },
            { "Defense", Defense },
            { "CurrentHealth", CurrentHealth },
            { "MaxHealth", MaxHealth },
            { "Damage", Damage },
            { "Regen", Regen },
            { "Experience", Experience },
            { "Tnl", Tnl },
            { "Level", Level },
            { "AttackGrowth", AttackGrowth },
            { "DefenseGrowth", DefenseGrowth },
            { "HealthGrowth", HealthGrowth },
            { "IsAlive", IsAlive },
            { "LastAttack", LastAttack }
        };
    }


នេះផ្តល់ឲ្យយើងនូវ dictionary ដែលមានរចនាប័ទ្ម
``{ "variable_name":value_of_variable }`` ដែលនឹងមានប្រយោជន៍នៅពេល
ផ្ទុក (loading)។

ការរក្សាទុក និងការអានទិន្នន័យ
------------------------------

ដូចដែលបានគ្របដណ្តប់នៅក្នុងមេរៀន :ref:`doc_filesystem` យើងនឹងត្រូវបើកឯកសារមួយ
ដើម្បីឲ្យយើងអាចសរសេរចូល ឬអានពីវា។ ឥឡូវនេះដែលយើងមានវិធីដើម្បី
ហៅក្រុមរបស់យើង និងទទួលបានទិន្នន័យពាក់ព័ន្ធរបស់ពួកវា ចូរប្រើថ្នាក់ :ref:`JSON<class_json>` ដើម្បី
បម្លែងវាទៅជា string ដែលងាយស្រួលរក្សាទុក ហើយរក្សាទុកពួកវានៅក្នុងឯកសារ។ ការធ្វើ
បែបនេះធានាថាបន្ទាត់នីមួយៗគឺជាវត្ថុផ្ទាល់ខ្លួនរបស់វា ដូច្នេះយើងមានវិធីងាយស្រួល
ក្នុងការទាញទិន្នន័យចេញពីឯកសារផងដែរ។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Note: This can be called from anywhere inside the tree. This function is
    # path independent.
    # Go through everything in the persist category and ask them to return a
    # dict of relevant variables.
    func save_game():
        var save_file = FileAccess.open("user://savegame.save", FileAccess.WRITE)
        var save_nodes = get_tree().get_nodes_in_group("Persist")
        for node in save_nodes:
            # Check the node is an instantiated scene so it can be instantiated again during load.
            if node.scene_file_path.is_empty():
                print("persistent node '%s' is not an instantiated scene, skipped" % node.name)
                continue

            # Check the node has a save function.
            if !node.has_method("save"):
                print("persistent node '%s' is missing a save() function, skipped" % node.name)
                continue

            # Call the node's save function.
            var node_data = node.call("save")

            # JSON provides a static method to serialized JSON string.
            var json_string = JSON.stringify(node_data)

            # Store the save dictionary as a new line in the save file.
            save_file.store_line(json_string)

 .. code-tab:: csharp

    // Note: This can be called from anywhere inside the tree. This function is
    // path independent.
    // Go through everything in the persist category and ask them to return a
    // dict of relevant variables.
    public void SaveGame()
    {
        using var saveFile = FileAccess.Open("user://savegame.save", FileAccess.ModeFlags.Write);

        var saveNodes = GetTree().GetNodesInGroup("Persist");
        foreach (Node saveNode in saveNodes)
        {
            // Check the node is an instantiated scene so it can be instantiated again during load.
            if (string.IsNullOrEmpty(saveNode.SceneFilePath))
            {
                GD.Print($"persistent node '{saveNode.Name}' is not an instantiated scene, skipped");
                continue;
            }

            // Check the node has a save function.
            if (!saveNode.HasMethod("Save"))
            {
                GD.Print($"persistent node '{saveNode.Name}' is missing a Save() function, skipped");
                continue;
            }

            // Call the node's save function.
            var nodeData = saveNode.Call("Save");

            // Json provides a static method to serialized JSON string.
            var jsonString = Json.Stringify(nodeData);

            // Store the save dictionary as a new line in the save file.
            saveFile.StoreLine(jsonString);
        }
    }


ហ្គេមត្រូវបានរក្សាទុក! ឥឡូវនេះ ដើម្បីផ្ទុក (load) យើងនឹងអានបន្ទាត់នីមួយៗ។
ប្រើវិធីសាស្ត្រ :ref:`parse<class_JSON_method_parse>` ដើម្បីអាន
JSON string ត្រឡប់ទៅជា dictionary វិញ ហើយបន្ទាប់មករំកិលតាម
dict ដើម្បីអានតម្លៃរបស់យើង។ ប៉ុន្តែដំបូង យើងនឹងត្រូវបង្កើតវត្ថុជាមុនសិន
ហើយយើងអាចប្រើតម្លៃ filename និង parent ដើម្បីសម្រេចការងារនោះ។ នេះគឺជាមុខងារ
load របស់យើង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Note: This can be called from anywhere inside the tree. This function
    # is path independent.
    func load_game():
        if not FileAccess.file_exists("user://savegame.save"):
            return # Error! We don't have a save to load.

        # We need to revert the game state so we're not cloning objects
        # during loading. This will vary wildly depending on the needs of a
        # project, so take care with this step.
        # For our example, we will accomplish this by deleting saveable objects.
        var save_nodes = get_tree().get_nodes_in_group("Persist")
        for i in save_nodes:
            i.queue_free()

        # Load the file line by line and process that dictionary to restore
        # the object it represents.
        var save_file = FileAccess.open("user://savegame.save", FileAccess.READ)
        while save_file.get_position() < save_file.get_length():
            var json_string = save_file.get_line()

            # Creates the helper class to interact with JSON.
            var json = JSON.new()

            # Check if there is any error while parsing the JSON string, skip in case of failure.
            var parse_result = json.parse(json_string)
            if not parse_result == OK:
                print("JSON Parse Error: ", json.get_error_message(), " in ", json_string, " at line ", json.get_error_line())
                continue

            # Get the data from the JSON object.
            var node_data = json.data

            # Firstly, we need to create the object and add it to the tree and set its position.
            var new_object = load(node_data["filename"]).instantiate()
            get_node(node_data["parent"]).add_child(new_object)
            new_object.position = Vector2(node_data["pos_x"], node_data["pos_y"])

            # Now we set the remaining variables.
            for i in node_data.keys():
                if i == "filename" or i == "parent" or i == "pos_x" or i == "pos_y":
                    continue
                new_object.set(i, node_data[i])

 .. code-tab:: csharp

    // Note: This can be called from anywhere inside the tree. This function is
    // path independent.
    public void LoadGame()
    {
        if (!FileAccess.FileExists("user://savegame.save"))
        {
            return; // Error! We don't have a save to load.
        }

        // We need to revert the game state so we're not cloning objects during loading.
        // This will vary wildly depending on the needs of a project, so take care with
        // this step.
        // For our example, we will accomplish this by deleting saveable objects.
        var saveNodes = GetTree().GetNodesInGroup("Persist");
        foreach (Node saveNode in saveNodes)
        {
            saveNode.QueueFree();
        }

        // Load the file line by line and process that dictionary to restore the object
        // it represents.
        using var saveFile = FileAccess.Open("user://savegame.save", FileAccess.ModeFlags.Read);

        while (saveFile.GetPosition() < saveFile.GetLength())
        {
            var jsonString = saveFile.GetLine();

            // Creates the helper class to interact with JSON.
            var json = new Json();
            var parseResult = json.Parse(jsonString);
            if (parseResult != Error.Ok)
            {
                GD.Print($"JSON Parse Error: {json.GetErrorMessage()} in {jsonString} at line {json.GetErrorLine()}");
                continue;
            }

            // Get the data from the JSON object.
            var nodeData = new Godot.Collections.Dictionary<string, Variant>((Godot.Collections.Dictionary)json.Data);

            // Firstly, we need to create the object and add it to the tree and set its position.
            var newObjectScene = GD.Load<PackedScene>(nodeData["Filename"].ToString());
            var newObject = newObjectScene.Instantiate<Node>();
            GetNode(nodeData["Parent"].ToString()).AddChild(newObject);
            newObject.Set(Node2D.PropertyName.Position, new Vector2((float)nodeData["PosX"], (float)nodeData["PosY"]));

            // Now we set the remaining variables.
            foreach (var (key, value) in nodeData)
            {
                if (key == "Filename" || key == "Parent" || key == "PosX" || key == "PosY")
                {
                    continue;
                }
                newObject.Set(key, value);
            }
        }
    }


ឥឡូវនេះ យើងអាចរក្សាទុក និងផ្ទុកចំនួនវត្ថុណាមួយដែលរៀបចំនៅ
ស្ទើរតែគ្រប់ទីកន្លែងទូទាំង scene tree! វត្ថុនីមួយៗអាចរក្សាទុកទិន្នន័យផ្សេងៗគ្នា
អាស្រ័យលើអ្វីដែលវាត្រូវការរក្សាទុក។

កំណត់ចំណាំមួយចំនួន
--------------------

យើងបានរំលងការរៀបចំស្ថានភាពហ្គេមសម្រាប់ការផ្ទុក។ ទីបំផុតវាអាស្រ័យលើ
អ្នកបង្កើតគម្រោងថាតើតក្កវិជ្ជា (logic) នេះភាគច្រើនត្រូវដាក់នៅកន្លែងណា។
រឿងនេះច្រើនតែស្មុគស្មាញ ហើយនឹងត្រូវកែសម្រួលយ៉ាងខ្លាំង
ដោយផ្អែកលើតម្រូវការនៃគម្រោងនីមួយៗ។

លើសពីនេះ ការអនុវត្តរបស់យើងសន្មត់ថាគ្មានវត្ថុ Persist ណាជាកូន (children) នៃវត្ថុ
Persist ផ្សេងទៀតទេ។ បើមិនដូច្នោះទេ ផ្លូវ (paths) មិនត្រឹមត្រូវនឹងត្រូវបានបង្កើត។ ដើម្បី
សម្រួលដល់វត្ថុ Persist ដែលនៅខាងក្នុងគ្នា (nested) សូមពិចារណារក្សាទុកវត្ថុជាដំណាក់កាល។
ផ្ទុកវត្ថុមេ (parent objects) ជាមុនសិន ដើម្បីឲ្យពួកវាមានសម្រាប់ការហៅ :ref:`add_child()
<class_node_method_add_child>`
នៅពេលដែលវត្ថុកូនត្រូវបានផ្ទុក។ អ្នកក៏នឹងត្រូវការវិធីមួយដើម្បីភ្ជាប់
កូនទៅមេផងដែរ ព្រោះ :ref:`NodePath
<class_nodepath>` ទំនងជានឹងមិនត្រឹមត្រូវទេ។

JSON ទល់នឹងការបម្លែងជាទម្រង់ប្រព័ន្ធគោលពីរ (binary serialization)
------------------------------------------------------------------

សម្រាប់ស្ថានភាពហ្គេមសាមញ្ញ JSON អាចដំណើរការបាន ហើយវាបង្កើតឯកសារដែលមនុស្សអាចអានបាន
ដែលងាយស្រួលក្នុងការស្វែងរកកំហុស (debug)។

ប៉ុន្តែ JSON មានដែនកំណត់ជាច្រើន។ ប្រសិនបើអ្នកត្រូវការរក្សាទុកស្ថានភាពហ្គេមដែលស្មុគស្មាញជាងនេះ ឬ
រក្សាទុកវាច្រើន :ref:`ការបម្លែងជាទម្រង់ប្រព័ន្ធគោលពីរ <doc_binary_serialization_api>`
អាចជាវិធីសាស្ត្រល្អជាង។

ដែនកំណត់របស់ JSON
~~~~~~~~~~~~~~~~~~

នេះគឺជាចំណុចសំខាន់ៗមួយចំនួនដែលត្រូវដឹងនៅពេលប្រើ JSON៖

* **ទំហំឯកសារ៖**
  JSON រក្សាទុកទិន្នន័យជាទម្រង់អត្ថបទ ដែលធំជាងទម្រង់ប្រព័ន្ធគោលពីរ (binary) ច្រើន។
* **ប្រភេទទិន្នន័យ៖**
  JSON ផ្តល់ជូនតែប្រភេទទិន្នន័យដែលមានកំណត់ប៉ុណ្ណោះ។ ប្រសិនបើអ្នកមានប្រភេទទិន្នន័យ
  ដែល JSON មិនមាន អ្នកនឹងត្រូវបម្លែងទិន្នន័យរបស់អ្នកទៅ និងមកពីប្រភេទដែល JSON អាចគ្រប់គ្រងបាន។
  ឧទាហរណ៍ ប្រភេទសំខាន់ៗមួយចំនួនដែល JSON មិនអាចញែក (parse) បានគឺ៖
  ``Vector2``, ``Vector3``, ``Color``, ``Rect2``, និង ``Quaternion``។
* **ត្រូវការតក្កវិជ្ជាផ្ទាល់ខ្លួនសម្រាប់ការអ៊ិនកូដ/ឌីកូដ៖**
  ប្រសិនបើអ្នកមានថ្នាក់ផ្ទាល់ខ្លួនណាមួយដែលអ្នកចង់រក្សាទុកជាមួយ JSON អ្នកនឹងត្រូវ
  សរសេរតក្កវិជ្ជាផ្ទាល់ខ្លួនរបស់អ្នកសម្រាប់ការអ៊ិនកូដ និងឌីកូដថ្នាក់ទាំងនោះ។

ការបម្លែងជាទម្រង់ប្រព័ន្ធគោលពីរ (Binary serialization)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

:ref:`ការបម្លែងជាទម្រង់ប្រព័ន្ធគោលពីរ <doc_binary_serialization_api>` គឺជាវិធីសាស្ត្រជំនួសមួយ
សម្រាប់ការរក្សាទុកស្ថានភាពហ្គេម ហើយអ្នកអាចប្រើវាជាមួយមុខងារ
``get_var`` និង ``store_var`` របស់ :ref:`class_FileAccess`។

* ការបម្លែងជាទម្រង់ប្រព័ន្ធគោលពីរគួរតែបង្កើតឯកសារតូចជាង JSON។
* ការបម្លែងជាទម្រង់ប្រព័ន្ធគោលពីរអាចគ្រប់គ្រងប្រភេទទិន្នន័យទូទៅភាគច្រើន។
* ការបម្លែងជាទម្រង់ប្រព័ន្ធគោលពីរត្រូវការតក្កវិជ្ជាផ្ទាល់ខ្លួនតិចជាងសម្រាប់ការអ៊ិនកូដ និងឌីកូដ
  ថ្នាក់ផ្ទាល់ខ្លួន។

សូមចំណាំថាមិនមែនគ្រប់លក្ខណៈសម្បត្តិ (properties) ទាំងអស់ត្រូវបានរួមបញ្ចូលនោះទេ។ មានតែលក្ខណៈសម្បត្តិដែលត្រូវបានកំណត់រចនាសម្ព័ន្ធ
ជាមួយទង់ :ref:`PROPERTY_USAGE_STORAGE<class_@GlobalScope_constant_PROPERTY_USAGE_STORAGE>`
ប៉ុណ្ណោះដែលនឹងត្រូវបានបម្លែង។ អ្នកអាចបន្ថែមទង់ប្រើប្រាស់ថ្មីទៅកាន់លក្ខណៈសម្បត្តិមួយដោយបដិសេធ (override) វិធីសាស្ត្រ
:ref:`_get_property_list<class_Object_private_method__get_property_list>`
នៅក្នុងថ្នាក់របស់អ្នក។ អ្នកក៏អាចពិនិត្យមើលថាតើការប្រើប្រាស់លក្ខណៈសម្បត្តិត្រូវបានកំណត់រចនាសម្ព័ន្ធយ៉ាងដូចម្តេចដោយ
ហៅ ``Object._get_property_list``។
សូមមើល :ref:`PropertyUsageFlags<enum_@GlobalScope_PropertyUsageFlags>` សម្រាប់
ទង់ប្រើប្រាស់ដែលអាចប្រើបាន។
