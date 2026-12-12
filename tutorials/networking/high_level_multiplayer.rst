.. _doc_high_level_multiplayer:

អ្នកលេងច្រើនកម្រិតខ្ពស់ (High-level multiplayer)
================================================

API កម្រិតខ្ពស់ ទល់នឹង កម្រិតទាប
--------------------------------

ខាងក្រោមនេះពន្យល់ពីភាពខុសគ្នានៃបណ្តាញកម្រិតខ្ពស់ និងកម្រិតទាបនៅក្នុង Godot ក៏ដូចជាមូលដ្ឋានគ្រឹះមួយចំនួន។ ប្រសិនបើអ្នកចង់ចាប់ផ្តើមភ្លាមៗ ហើយបន្ថែមបណ្តាញទៅ nodes ដំបូងរបស់អ្នក សូមរំលងទៅ `ការចាប់ផ្តើមបណ្តាញ`_ ខាងក្រោម។ ប៉ុន្តែត្រូវប្រាកដថាអានផ្នែកដែលនៅសល់នៅពេលក្រោយ!

Godot តែងតែគាំទ្របណ្តាញកម្រិតទាបស្តង់ដារតាមរយៈ :abbr:`UDP (User Datagram Protocol)`, :abbr:`TCP (Transmission Control Protocol)` និងពិធីការកម្រិតខ្ពស់មួយចំនួនដូចជា :abbr:`HTTP (Hypertext Transfer Protocol)` និង :abbr:`SSL (Secure Sockets Layer)`។
ពិធីការទាំងនេះមានភាពបត់បែន ហើយអាចប្រើសម្រាប់ស្ទើរតែគ្រប់យ៉ាង។ ទោះជាយ៉ាងណាក៏ដោយ ការប្រើប្រាស់ពួកវាដើម្បីធ្វើសមកាលកម្មស្ថានភាពហ្គេមដោយដៃអាចជាការងារដ៏ច្រើនសន្ធឹកសន្ធាប់។ ពេលខ្លះការងារនោះមិនអាចជៀសវាងបាន ឬមានតម្លៃគួរធ្វើ ឧទាហរណ៍នៅពេលធ្វើការជាមួយការអនុវត្ត server ផ្ទាល់ខ្លួននៅផ្នែក backend។ ប៉ុន្តែក្នុងករណីភាគច្រើន វាមានតម្លៃក្នុងការពិចារណា API បណ្តាញកម្រិតខ្ពស់របស់ Godot ដែលលះបង់ការគ្រប់គ្រងលម្អិតខ្លះនៃបណ្តាញកម្រិតទាប ដើម្បីភាពងាយស្រួលក្នុងការប្រើប្រាស់កាន់តែច្រើន។

នេះគឺដោយសារតែដែនកំណត់ដែលមានស្រាប់នៃពិធីការកម្រិតទាប៖

- TCP ធានាថា packets នឹងមកដល់ដោយអាចទុកចិត្តបាន និងតាមលំដាប់លំដោយជានិច្ច ប៉ុន្តែ latency ជាទូទៅខ្ពស់ជាងដោយសារការកែកំហុស (error correction)។
  វាក៏ជាពិធីការដ៏ស្មុគស្មាញមួយផងដែរ ព្រោះវាយល់ពីអ្វីទៅជា "ការតភ្ជាប់" (connection) និងបង្កើនប្រសិទ្ធភាពសម្រាប់គោលដៅដែលជារឿយៗមិនសមនឹងកម្មវិធីដូចជាហ្គេម multiplayer ទេ។ Packets ត្រូវបាន buffer ដើម្បីផ្ញើជាបាច់ធំៗ ដោយដោះដូរយក overhead ក្នុងមួយ packet តិចជាងមុន ដើម្បី latency ខ្ពស់ជាងមុន។ នេះអាចមានប្រយោជន៍សម្រាប់របស់ដូចជា HTTP ប៉ុន្តែជាទូទៅមិនមែនសម្រាប់ហ្គេមទេ។ ផ្នែកខ្លះនៃរឿងនេះអាចកំណត់រចនាសម្ព័ន្ធ និងបិទបាន (ឧ. ដោយបិទ "ក្បួនដោះស្រាយ Nagle" សម្រាប់ការតភ្ជាប់ TCP)។
- UDP គឺជាពិធីការសាមញ្ញជាង ដែលគ្រាន់តែផ្ញើ packets ប៉ុណ្ណោះ (ហើយមិនមានគោលគំនិតនៃ "ការតភ្ជាប់" ទេ)។ ការគ្មានការកែកំហុស
  ធ្វើឱ្យវាលឿនគួរសម (low latency) ប៉ុន្តែ packets អាចបាត់បង់តាមផ្លូវ ឬទទួលបានក្នុងលំដាប់ខុស។
  បន្ថែមពីលើនេះ MTU (ទំហំ packet អតិបរមា) សម្រាប់ UDP ជាទូទៅទាប (ត្រឹមតែពីរបីរយ bytes ប៉ុណ្ណោះ) ដូច្នេះការបញ្ជូន
  packets ធំជាងនេះមានន័យថាត្រូវបំបែកពួកវា រៀបចំឡើងវិញ និងព្យាយាមម្តងទៀតប្រសិនបើផ្នែកណាមួយបរាជ័យ។

ជាទូទៅ TCP អាចត្រូវបានគិតថាជា អាចទុកចិត្តបាន មានលំដាប់ និងយឺត; UDP ជា មិនអាចទុកចិត្តបាន គ្មានលំដាប់ និងលឿន។
ដោយសារភាពខុសគ្នាដ៏ធំនៃដំណើរការ ជារឿយៗវាសមហេតុផលក្នុងការបង្កើតឡើងវិញនូវផ្នែកនៃ TCP ដែលចង់បានសម្រាប់ហ្គេម (ភាពជឿជាក់ស្រេចចិត្ត និងលំដាប់ packet) ខណៈពេលជៀសវាងផ្នែកដែលមិនចង់បាន (មុខងារគ្រប់គ្រងការកកស្ទះ/ចរាចរណ៍, ក្បួនដោះស្រាយ Nagle ។ល។)។ ដោយសាររឿងនេះ ម៉ាស៊ីនហ្គេមភាគច្រើនភ្ជាប់មកជាមួយការអនុវត្តបែបនេះ ហើយ Godot ក៏មិនលើកលែងដែរ។

សរុបមក អ្នកអាចប្រើ API បណ្តាញកម្រិតទាបសម្រាប់ការគ្រប់គ្រងអតិបរមា និងអនុវត្តអ្វីៗគ្រប់យ៉ាងនៅលើពិធីការបណ្តាញទទេ ឬប្រើ API កម្រិតខ្ពស់ដែលផ្អែកលើ :ref:`SceneTree <class_SceneTree>` ដែលធ្វើការងារធ្ងន់ៗភាគច្រើននៅពីក្រោយឆាកតាមរបៀបដែលត្រូវបានបង្កើនប្រសិទ្ធភាពជាទូទៅ។

.. note:: វេទិកាដែលគាំទ្រភាគច្រើនរបស់ Godot ផ្តល់ជូនមុខងារបណ្តាញកម្រិតខ្ពស់ និងកម្រិតទាបដែលបានរៀបរាប់ទាំងអស់ ឬភាគច្រើន។
          ទោះជាយ៉ាងណាក៏ដោយ ដោយសារបណ្តាញតែងតែពឹងផ្អែកយ៉ាងខ្លាំងលើផ្នែករឹង និងប្រព័ន្ធប្រតិបត្តិការ
          មុខងារមួយចំនួនអាចផ្លាស់ប្តូរ ឬមិនមាននៅលើវេទិកាគោលដៅមួយចំនួន។ គួរឱ្យកត់សម្គាល់បំផុត
          វេទិកា HTML5 បច្ចុប្បន្នផ្តល់ជូនការគាំទ្រ WebSockets និង WebRTC ប៉ុន្តែខ្វះមុខងារកម្រិតខ្ពស់មួយចំនួន ក៏
          ដូចជាការចូលប្រើដោយផ្ទាល់ទៅកាន់ពិធីការកម្រិតទាបដូចជា TCP និង UDP។

.. note:: បន្ថែមអំពី TCP/IP, UDP និងបណ្តាញ៖
          https://gafferongames.com/post/udp_vs_tcp/

          Gaffer On Games មានអត្ថបទមានប្រយោជន៍ជាច្រើនអំពីបណ្តាញក្នុងហ្គេម
          (`នៅទីនេះ <https://gafferongames.com/categories/game-networking/>`__) រួមទាំងការណែនាំដ៏ទូលំទូលាយ
          `introduction to networking models in games <https://gafferongames.com/post/what_every_programmer_needs_to_know_about_game_networking/>`__។

.. warning:: ការបន្ថែមបណ្តាញទៅក្នុងហ្គេមរបស់អ្នកភ្ជាប់មកជាមួយការទទួលខុសត្រូវមួយចំនួន។
             វាអាចធ្វើឱ្យកម្មវិធីរបស់អ្នកងាយរងគ្រោះប្រសិនបើធ្វើខុស ហើយអាចនាំឱ្យមានការបន្លំ ឬការកេងប្រវ័ញ្ចចន្លោះប្រហោង (exploits)។
             វាថែមទាំងអាចអនុញ្ញាតឱ្យអ្នកវាយប្រហារគ្រប់គ្រងម៉ាស៊ីនដែលកម្មវិធីរបស់អ្នកដំណើរការ
             ហើយប្រើ servers របស់អ្នកដើម្បីផ្ញើសារឥតបានការ (spam) វាយប្រហារអ្នកដទៃ ឬលួចទិន្នន័យអ្នកប្រើប្រាស់របស់អ្នក ប្រសិនបើពួកគេលេងហ្គេមរបស់អ្នក។

             នេះតែងតែជាករណីនៅពេលដែលបណ្តាញពាក់ព័ន្ធ ហើយមិនមានអ្វីទាក់ទងនឹង Godot ទេ។
             ជាការពិតណាស់ អ្នកអាចពិសោធន៍បាន ប៉ុន្តែនៅពេលអ្នកចេញផ្សាយកម្មវិធីបណ្តាញ
             ត្រូវយកចិត្តទុកដាក់ចំពោះកង្វល់សុវត្ថិភាពដែលអាចកើតមានជានិច្ច។

អរូបីកម្រិតមធ្យម (Mid-level abstraction)
------------------------------------------

មុនពេលចូលទៅក្នុងរបៀបដែលយើងចង់ធ្វើសមកាលកម្មហ្គេមឆ្លងកាត់បណ្តាញ វាអាចមានប្រយោជន៍ក្នុងការយល់ពីរបៀបដែល API បណ្តាញមូលដ្ឋានសម្រាប់ការធ្វើសមកាលកម្មដំណើរការ។

Godot ប្រើវត្ថុកម្រិតមធ្យមគឺ :ref:`MultiplayerPeer <class_MultiplayerPeer>`។
វត្ថុនេះមិនត្រូវបានបង្កើតដោយផ្ទាល់ទេ ប៉ុន្តែត្រូវបានរចនាឡើងដើម្បីឱ្យការអនុវត្ត C++ ជាច្រើនអាចផ្តល់វាបាន។

វត្ថុនេះទទួលមរតកពី :ref:`PacketPeer <class_PacketPeer>` ដូច្នេះវាទទួលមរតកវិធីសាស្ត្រមានប្រយោជន៍ទាំងអស់សម្រាប់ការ serialize ការផ្ញើ និងការទទួលទិន្នន័យ។ លើសពីនេះ វាបន្ថែមវិធីសាស្ត្រដើម្បីកំណត់ peer, របៀបផ្ទេរ (transfer mode) ។ល។ វាក៏រួមបញ្ចូល signals ដែលនឹងប្រាប់អ្នកនៅពេល peers ភ្ជាប់ ឬផ្តាច់។

ចំណុចប្រទាក់ថ្នាក់នេះអាចអរូបីកម្ម (abstract) ប្រភេទភាគច្រើននៃស្រទាប់បណ្តាញ topologies និងបណ្ណាល័យ។ តាមលំនាំដើម Godot
ផ្តល់នូវការអនុវត្តមួយដែលផ្អែកលើ ENet (:ref:`ENetMultiplayerPeer <class_ENetMultiplayerPeer>`)
មួយផ្អែកលើ WebRTC (:ref:`WebRTCMultiplayerPeer <class_WebRTCMultiplayerPeer>`) និងមួយផ្អែកលើ WebSocket
(:ref:`WebSocketMultiplayerPeer <class_WebSocketMultiplayerPeer>`) ប៉ុន្តែវាអាចត្រូវបានប្រើដើម្បីអនុវត្ត
APIs ទូរស័ព្ទ (សម្រាប់ ad hoc WiFi, Bluetooth) ឬ APIs បណ្តាញជាក់លាក់សម្រាប់ឧបករណ៍/កុងសូលផ្ទាល់ខ្លួន។

សម្រាប់ករណីទូទៅភាគច្រើន ការប្រើប្រាស់វត្ថុនេះដោយផ្ទាល់មិនត្រូវបានលើកទឹកចិត្តទេ ដោយសារ Godot ផ្តល់មធ្យោបាយបណ្តាញកម្រិតខ្ពស់ជាងនេះ។
វត្ថុនេះនៅតែត្រូវបានផ្តល់ជូនក្នុងករណីដែលហ្គេមមានតម្រូវការជាក់លាក់សម្រាប់ API កម្រិតទាបជាង។

ការពិចារណាលើការបង្ហោះ (Hosting considerations)
----------------------------------------------

នៅពេលបង្ហោះ server នោះ clients នៅលើ :abbr:`LAN (Local Area Network)` របស់អ្នកអាច
ភ្ជាប់ដោយប្រើអាសយដ្ឋាន IP ខាងក្នុងដែលជាធម្មតាមានទម្រង់
``192.168.*.*``។ អាសយដ្ឋាន IP ខាងក្នុងនេះ **មិនអាច** ចូលទៅដល់ដោយ
clients នៅខាងក្រៅ LAN បានទេ ដូចជាអ្នកដែលត្រូវការភ្ជាប់តាមអ៊ីនធឺណិត។

នៅលើ Windows អ្នកអាចរកអាសយដ្ឋាន IP ខាងក្នុងរបស់អ្នកដោយបើក command prompt
ហើយវាយបញ្ចូល ``ipconfig``។ នៅលើ macOS បើក Terminal ហើយវាយបញ្ចូល ``ifconfig``។ នៅលើ
Linux បើក terminal ហើយវាយបញ្ចូល ``ip addr``។

ប្រសិនបើអ្នកកំពុងបង្ហោះ server នៅលើម៉ាស៊ីនផ្ទាល់ខ្លួនរបស់អ្នក ហើយចង់ឱ្យ clients ដែលមិនមែននៅក្នុង LAN
ភ្ជាប់ទៅវា អ្នកប្រហែលជាត្រូវ *forward* server port នៅលើ router របស់អ្នក។
នេះត្រូវបានទាមទារដើម្បីធ្វើឱ្យ server របស់អ្នកអាចចូលប្រើបានពីអ៊ីនធឺណិត ដោយសារការតភ្ជាប់តាមផ្ទះភាគច្រើនប្រើប្រាស់ `NAT
<https://en.wikipedia.org/wiki/Network_address_translation>`__។ API multiplayer កម្រិតខ្ពស់របស់ Godot
ប្រើតែ UDP ប៉ុណ្ណោះ ដូច្នេះអ្នកត្រូវតែ forward port ជា UDP មិនមែនត្រឹមតែ TCP ទេ។

បន្ទាប់ពី forward UDP port និងធានាថា server របស់អ្នកប្រើ port នោះ អ្នកអាច
ប្រើ `គេហទំព័រនេះ <https://icanhazip.com/>`__ ដើម្បីស្វែងរកអាសយដ្ឋាន IP សាធារណៈរបស់អ្នក។
បន្ទាប់មកផ្តល់អាសយដ្ឋាន IP សាធារណៈនេះទៅកាន់ Internet clients ណាមួយដែលចង់ភ្ជាប់ទៅ
server របស់អ្នក។

API multiplayer កម្រិតខ្ពស់របស់ Godot ប្រើកំណែដែលបានកែប្រែនៃ ENet ដែលអនុញ្ញាត
សម្រាប់ការគាំទ្រ IPv6 ពេញលេញ។

ការចាប់ផ្តើមបណ្តាញ
------------------

បណ្តាញកម្រិតខ្ពស់នៅក្នុង Godot ត្រូវបានគ្រប់គ្រងដោយ :ref:`SceneTree <class_SceneTree>`។

Node នីមួយៗមានលក្ខណៈសម្បត្តិ ``multiplayer`` ដែលជាសេចក្តីយោងទៅកាន់ instance នៃ ``MultiplayerAPI`` ដែលបានកំណត់រចនាសម្ព័ន្ធសម្រាប់វា
ដោយ scene tree។ ដំបូងឡើយ រាល់ node ត្រូវបានកំណត់រចនាសម្ព័ន្ធជាមួយវត្ថុ ``MultiplayerAPI`` លំនាំដើមដូចគ្នា។

វាអាចទៅរួចក្នុងការបង្កើតវត្ថុ ``MultiplayerAPI`` ថ្មី ហើយកំណត់វាទៅ ``NodePath`` នៅក្នុង scene tree
ដែលនឹងបដិសេធ ``multiplayer`` សម្រាប់ node នៅផ្លូវនោះ និងកូនចៅទាំងអស់របស់វា។
នេះអនុញ្ញាតឱ្យ sibling nodes ត្រូវបានកំណត់រចនាសម្ព័ន្ធជាមួយ peers ផ្សេងៗគ្នា ដែលធ្វើឱ្យវាអាចដំណើរការ server
និង client ក្នុងពេលដំណាលគ្នានៅក្នុង instance តែមួយនៃ Godot។

.. tabs::
 .. code-tab:: gdscript GDScript

    # By default, these expressions are interchangeable.
    multiplayer # Get the MultiplayerAPI object configured for this node.
    get_tree().get_multiplayer() # Get the default MultiplayerAPI object.

 .. code-tab:: csharp

    // By default, these expressions are interchangeable.
    Multiplayer; // Get the MultiplayerAPI object configured for this node.
    GetTree().GetMultiplayer(); // Get the default MultiplayerAPI object.

ដើម្បីចាប់ផ្តើមបណ្តាញ វត្ថុ ``MultiplayerPeer`` មួយត្រូវតែត្រូវបានបង្កើត ចាប់ផ្តើមជា server ឬ client
ហើយបញ្ជូនទៅកាន់ ``MultiplayerAPI``។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Create client.
    var peer = ENetMultiplayerPeer.new()
    peer.create_client(IP_ADDRESS, PORT)
    multiplayer.multiplayer_peer = peer

    # Create server.
    var peer = ENetMultiplayerPeer.new()
    peer.create_server(PORT, MAX_CLIENTS)
    multiplayer.multiplayer_peer = peer

 .. code-tab:: csharp

    // Create client.
    var peer = new ENetMultiplayerPeer();
    peer.CreateClient(IPAddress, Port);
    Multiplayer.MultiplayerPeer = peer;

    // Create server.
    var peer = new ENetMultiplayerPeer();
    peer.CreateServer(Port, MaxClients);
    Multiplayer.MultiplayerPeer = peer;

ដើម្បីបញ្ចប់បណ្តាញ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    multiplayer.multiplayer_peer = OfflineMultiplayerPeer.new()

 .. code-tab:: csharp

    Multiplayer.MultiplayerPeer = null;

.. warning::

    នៅពេល export ទៅកាន់ Android ត្រូវប្រាកដថាបានបើកសិទ្ធិ ``INTERNET``
    នៅក្នុង Android export preset មុនពេល export គម្រោង ឬ
    ប្រើប្រាស់ one-click deploy។ បើមិនដូច្នោះទេ ការទំនាក់ទំនងបណ្តាញគ្រប់ប្រភេទនឹងត្រូវបាន
    រារាំងដោយ Android។

ការគ្រប់គ្រងការតភ្ជាប់
----------------------

Peer នីមួយៗត្រូវបានផ្តល់ ID ពិសេសមួយ។ ID របស់ server តែងតែជា 1 ហើយ clients ត្រូវបានផ្តល់ចំនួនគត់វិជ្ជមានចៃដន្យ។

ការឆ្លើយតបទៅនឹងការភ្ជាប់ ឬការផ្តាច់គឺអាចធ្វើទៅបានដោយភ្ជាប់ទៅ signals របស់ ``MultiplayerAPI``៖

- ``peer_connected(id: int)`` signal នេះត្រូវបានបញ្ចេញនៅលើ peers ដែលមានស្រាប់ទាំងអស់ ដោយ ``id`` ត្រូវគ្នានឹង ID នៃ peer ដែលទើបភ្ជាប់ថ្មី។
  វាក៏ត្រូវបានបញ្ចេញនៅលើ peer ថ្មីម្តងសម្រាប់ peer ដែលមានស្រាប់នីមួយៗផងដែរ ដោយរាល់ដង ``id`` ត្រូវគ្នានឹង ID របស់ peer នោះ។
- ``peer_disconnected(id: int)`` signal នេះត្រូវបានបញ្ចេញនៅលើរាល់ peer ដែលនៅសល់នៅពេលមួយផ្តាច់ ដោយ ``id`` ត្រូវគ្នានឹង ID
  នៃ peer ដែលបានផ្តាច់។

អ្វីដែលនៅសល់ត្រូវបានបញ្ចេញតែនៅលើ clients ប៉ុណ្ណោះ៖

- ``connected_to_server()``
- ``connection_failed()``
- ``server_disconnected()``

ដើម្បីទទួលបាន ID ពិសេសនៃ peer ដែលពាក់ព័ន្ធ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    multiplayer.get_unique_id()

 .. code-tab:: csharp

    Multiplayer.GetUniqueId();


ដើម្បីពិនិត្យមើលថាតើ peer គឺជា server ឬ client៖

.. tabs::
 .. code-tab:: gdscript GDScript

    multiplayer.is_server()

 .. code-tab:: csharp

    Multiplayer.IsServer();

.. _doc_high_level_multiplayer_rpcs:

ការហៅដំណើរការពីចម្ងាយ (Remote procedure calls)
-----------------------------------------------

Remote procedure calls ឬ RPCs គឺជាមុខងារដែលអាចហៅនៅលើ peers ផ្សេងទៀតបាន។ ដើម្បីបង្កើតមួយ ចូរប្រើ annotation ``@rpc``
នៅពីមុខនិយមន័យមុខងារ។ ដើម្បីហៅ RPC ចូរប្រើវិធីសាស្ត្រ ``rpc()`` របស់ ``Callable`` ដើម្បីហៅនៅក្នុង peer នីមួយៗ ឬ ``rpc_id()`` ដើម្បី
ហៅនៅក្នុង peer ជាក់លាក់មួយ។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        if multiplayer.is_server():
            print_once_per_client.rpc()

    @rpc
    func print_once_per_client():
        print("I will be printed to the console once per each connected client.")

 .. code-tab:: csharp

    public override void _Ready()
    {
        if (Multiplayer.IsServer())
        {
            Rpc(MethodName.PrintOncePerClient);
        }
    }

    [Rpc]
    private void PrintOncePerClient()
    {
        GD.Print("I will be printed to the console once per each connected client.");
    }


RPCs នឹងមិន serialize Objects ឬ Callables ឡើយ។

ដើម្បីឱ្យការហៅពីចម្ងាយទទួលបានជោគជ័យ node ដែលផ្ញើ និង node ដែលទទួលត្រូវមាន ``NodePath`` ដូចគ្នា ដែលមានន័យថាពួកវា
ត្រូវតែមានឈ្មោះដូចគ្នា។ នៅពេលប្រើ ``add_child()`` សម្រាប់ nodes ដែលរំពឹងថានឹងប្រើ RPCs ចូរកំណត់អាគុយម៉ង់
``force_readable_name`` ទៅជា ``true``។

.. warning::

    ប្រសិនបើមុខងារមួយត្រូវបានដាក់ annotation ``@rpc`` នៅលើស្គ្រីប client (ឬស្គ្រីប server)
    នោះមុខងារនេះក៏ត្រូវតែត្រូវបានប្រកាសនៅលើស្គ្រីប server (ឬស្គ្រីប client) ផងដែរ។
    RPCs ទាំងពីរត្រូវតែមាន signature ដូចគ្នា ដែលត្រូវបានវាយតម្លៃដោយ checksum នៃ **RPCs ទាំងអស់**។
    RPCs ទាំងអស់នៅក្នុងស្គ្រីបមួយត្រូវបានពិនិត្យក្នុងពេលតែមួយ ហើយ RPCs ទាំងអស់ត្រូវតែត្រូវបានប្រកាសនៅលើទាំងស្គ្រីប client
    និងស្គ្រីប server **សូម្បីតែមុខងារដែលបច្ចុប្បន្នមិនត្រូវបានប្រើប្រាស់ក៏ដោយ**។

    Signature នៃ RPC រួមមានការប្រកាស ``@rpc()``, មុខងារ, ប្រភេទត្រឡប់ (return type)
    **និង** NodePath។ ប្រសិនបើ RPC មួយស្ថិតនៅក្នុងស្គ្រីបដែលភ្ជាប់ទៅ ``/root/Main/Node1`` នោះវា
    ត្រូវតែស្ថិតនៅក្នុងផ្លូវ និង node ដូចគ្នាបេះបិទទាំងនៅលើស្គ្រីប client និងស្គ្រីប
    server។ អាគុយម៉ង់មុខងារមិនត្រូវបានពិនិត្យសម្រាប់ការផ្គូផ្គងរវាងកូដ server និង client ទេ
    (ឧទាហរណ៍៖ ``func sendstuff():`` និង ``func sendstuff(arg1, arg2):`` **នឹងឆ្លងកាត់** ការផ្គូផ្គង
    signature)។

    ប្រសិនបើលក្ខខណ្ឌទាំងនេះមិនត្រូវបានបំពេញ (ប្រសិនបើ RPCs ទាំងអស់មិនឆ្លងកាត់ការផ្គូផ្គង signature) ស្គ្រីបអាចបោះពុម្ព
    កំហុស ឬបង្កឱ្យមានអាកប្បកិរិយាមិនចង់បាន។ សារកំហុសអាចមិនទាក់ទងនឹងមុខងារ RPC ដែលអ្នកកំពុង
    បង្កើត និងសាកល្បងនាពេលបច្ចុប្បន្នទេ។

    សូមមើលការពន្យល់បន្ថែម និងការដោះស្រាយបញ្ហានៅលើ `ប្រកាសនេះ <https://github.com/godotengine/godot/issues/57869#issuecomment-1034215138>`__។

Annotation អាចទទួលយកអាគុយម៉ង់មួយចំនួន ដែលមានតម្លៃលំនាំដើម។ ``@rpc`` គឺសមមូលនឹង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @rpc("authority", "call_remote", "reliable", 0)

 .. code-tab:: csharp

    [Rpc(MultiplayerApi.RpcMode.Authority, CallLocal = false, TransferMode = MultiplayerPeer.TransferModeEnum.Reliable, TransferChannel = 0)]

ប៉ារ៉ាម៉ែត្រ និងមុខងាររបស់វាមានដូចខាងក្រោម៖

``mode``:

- ``"authority"``៖ មានតែ multiplayer authority ប៉ុណ្ណោះដែលអាចហៅពីចម្ងាយបាន។
  Authority គឺជា server តាមលំនាំដើម ប៉ុន្តែអាចផ្លាស់ប្តូរតាម node នីមួយៗដោយប្រើ
  :ref:`Node.set_multiplayer_authority <class_Node_method_set_multiplayer_authority>`។
- ``"any_peer"``៖ Clients ត្រូវបានអនុញ្ញាតឱ្យហៅពីចម្ងាយ។ មានប្រយោជន៍សម្រាប់ការផ្ទេរការបញ្ចូលរបស់អ្នកប្រើប្រាស់។

``sync``:

- ``"call_remote"``៖ មុខងារនឹងមិនត្រូវបានហៅនៅលើ local peer ទេ។
- ``"call_local"``៖ មុខងារអាចត្រូវបានហៅនៅលើ local peer។ មានប្រយោជន៍នៅពេល server ក៏ជាអ្នកលេងផងដែរ។

``transfer_mode``:

- ``"unreliable"`` Packets មិនត្រូវបានទទួលស្គាល់ (acknowledged) ទេ អាចបាត់បង់ និងអាចមកដល់ក្នុងលំដាប់ណាមួយក៏បាន។
- ``"unreliable_ordered"`` Packets ត្រូវបានទទួលតាមលំដាប់ដែលពួកវាត្រូវបានផ្ញើ។ នេះត្រូវបានសម្រេចដោយមិនអើពើនឹង packets ដែលមកដល់ក្រោយ ប្រសិនបើមួយផ្សេងទៀតដែលត្រូវបានផ្ញើបន្ទាប់ពីពួកវាត្រូវបានទទួលរួចហើយ។ អាចបណ្តាលឱ្យបាត់បង់ packet ប្រសិនបើប្រើមិនត្រឹមត្រូវ។
- ``"reliable"`` ការព្យាយាមផ្ញើឡើងវិញត្រូវបានផ្ញើរហូតដល់ packets ត្រូវបានទទួលស្គាល់ ហើយលំដាប់របស់វាត្រូវបានរក្សា។ មានផលប៉ះពាល់ដល់ដំណើរការយ៉ាងខ្លាំង។

``transfer_channel`` គឺជាលិបិក្រមឆានែល (channel index)។

3 ដំបូងអាចត្រូវបានបញ្ជូនតាមលំដាប់ណាមួយ ប៉ុន្តែ ``transfer_channel`` ត្រូវតែនៅចុងក្រោយជានិច្ច។

មុខងារ ``multiplayer.get_remote_sender_id()`` អាចត្រូវបានប្រើដើម្បីទទួលបាន ID ពិសេសរបស់អ្នកផ្ញើ rpc នៅពេលប្រើនៅក្នុងមុខងារដែលហៅដោយ rpc។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _on_some_input(): # Connected to some input.
        transfer_some_input.rpc_id(1) # Send the input only to the server.


    # Call local is required if the server is also a player.
    @rpc("any_peer", "call_local", "reliable")
    func transfer_some_input():
        # The server knows who sent the input.
        var sender_id = multiplayer.get_remote_sender_id()
        # Process the input and affect game logic.

 .. code-tab:: csharp

    private void OnSomeInput() // Connected to some input.
    {
        RpcId(1, MethodName.TransferSomeInput); // Send the input only to the server.
    }

    // Call local is required if the server is also a player.
    [Rpc(MultiplayerApi.RpcMode.AnyPeer, CallLocal = true, TransferMode = MultiplayerPeer.TransferModeEnum.Reliable)]
    private void TransferSomeInput()
    {
        // The server knows who sent the input.
        int senderId = Multiplayer.GetRemoteSenderId();
        // Process the input and affect game logic.
    }

.. note::

    វិធីសាស្ត្រ RPC ត្រូវតែត្រូវបានកំណត់នៅលើថ្នាក់ដែលទទួលមរតកពី :ref:`class_Node`។ ការព្យាយាម
    ប្រើការហៅ RPC កម្រិតខ្ពស់លើវិធីសាស្ត្រដែលបានកំណត់តែនៅក្នុងថ្នាក់ដែលមិនមែនជា Node
    (ដូចជា Resource) នឹងបណ្តាលឱ្យមានកំហុសក្នុងពេលដំណើរការ (runtime errors)។

ឆានែល (Channels)
-----------------
ពិធីការបណ្តាញទំនើបគាំទ្រ channels ដែលជាការតភ្ជាប់ដាច់ដោយឡែកនៅក្នុងការតភ្ជាប់។ នេះអនុញ្ញាតឱ្យមាន
ស្ទ្រីមនៃ packets ច្រើនដែលមិនជ្រៀតជ្រែកគ្នាទៅវិញទៅមក។

ឧទាហរណ៍ សារទាក់ទងនឹងការជជែកក្នុងហ្គេម និងសារស្នូលនៃការលេងហ្គេមមួយចំនួនគួរតែត្រូវបានផ្ញើដោយអាចទុកចិត្តបានទាំងអស់ ប៉ុន្តែសារ
ការលេងហ្គេមមិនគួររង់ចាំឱ្យសារជជែកត្រូវបានទទួលស្គាល់នោះទេ។ នេះអាចសម្រេចបានដោយប្រើ channels ផ្សេងៗគ្នា។

Channels ក៏មានប្រយោជន៍ផងដែរនៅពេលប្រើជាមួយរបៀបផ្ទេរ unreliable ordered។ ការផ្ញើ packets ដែលមានទំហំប្រែប្រួលជាមួយរបៀបផ្ទេរនេះអាច
បណ្តាលឱ្យបាត់បង់ packet ដោយសារ packets ដែលមកដល់យឺតជាងត្រូវបានមិនអើពើ។ ការបំបែកពួកវាទៅជាស្ទ្រីមច្រើននៃ packets ដែលមានលក្ខណៈដូចគ្នា
ដោយប្រើ channels អនុញ្ញាតឱ្យផ្ទេរតាមលំដាប់ដោយបាត់បង់ packet តិចតួច និងគ្មានការពិន័យ latency ដែលបង្កឡើងដោយរបៀប reliable។

Channel លំនាំដើមដែលមានលិបិក្រម 0 តាមពិតគឺជា channels បីផ្សេងគ្នា - មួយសម្រាប់របៀបផ្ទេរនីមួយៗ។

ឧទាហរណ៍ការអនុវត្ត Lobby
-------------------------

នេះគឺជាឧទាហរណ៍ lobby ដែលអាចដោះស្រាយ peers ចូលរួម និងចាកចេញ ជូនដំណឹងដល់ឈុត UI តាមរយៈ signals និងចាប់ផ្តើមហ្គេមបន្ទាប់ពី clients ទាំងអស់
បានផ្ទុកឈុតហ្គេមរួចរាល់។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node

    # Autoload named Lobby

    # These signals can be connected to by a UI lobby scene or the game scene.
    signal player_connected(peer_id, player_info)
    signal player_disconnected(peer_id)
    signal server_disconnected

    const PORT = 7000
    const DEFAULT_SERVER_IP = "127.0.0.1" # IPv4 localhost
    const MAX_CONNECTIONS = 20

    # This will contain player info for every player,
    # with the keys being each player's unique IDs.
    var players = {}

    # This is the local player info. This should be modified locally
    # before the connection is made. It will be passed to every other peer.
    # For example, the value of "name" can be set to something the player
    # entered in a UI scene.
    var player_info = {"name": "Name"}

    var players_loaded = 0



    func _ready():
        multiplayer.peer_connected.connect(_on_player_connected)
        multiplayer.peer_disconnected.connect(_on_player_disconnected)
        multiplayer.connected_to_server.connect(_on_connected_ok)
        multiplayer.connection_failed.connect(_on_connected_fail)
        multiplayer.server_disconnected.connect(_on_server_disconnected)


    func join_game(address = ""):
        if address.is_empty():
            address = DEFAULT_SERVER_IP
        var peer = ENetMultiplayerPeer.new()
        var error = peer.create_client(address, PORT)
        if error:
            return error
        multiplayer.multiplayer_peer = peer


    func create_game():
        var peer = ENetMultiplayerPeer.new()
        var error = peer.create_server(PORT, MAX_CONNECTIONS)
        if error:
            return error
        multiplayer.multiplayer_peer = peer

        players[1] = player_info
        player_connected.emit(1, player_info)


    func remove_multiplayer_peer():
        multiplayer.multiplayer_peer = OfflineMultiplayerPeer.new()
        players.clear()


    # When the server decides to start the game from a UI scene,
    # do Lobby.load_game.rpc(filepath)
    @rpc("call_local", "reliable")
    func load_game(game_scene_path):
        get_tree().change_scene_to_file(game_scene_path)


    # Every peer will call this when they have loaded the game scene.
    @rpc("any_peer", "call_local", "reliable")
    func player_loaded():
        if multiplayer.is_server():
            players_loaded += 1
            if players_loaded == players.size():
                $/root/Game.start_game()
                players_loaded = 0


    # When a peer connects, send them my player info.
    # This allows transfer of all desired data for each player, not only the unique ID.
    func _on_player_connected(id):
        _register_player.rpc_id(id, player_info)


    @rpc("any_peer", "reliable")
    func _register_player(new_player_info):
        var new_player_id = multiplayer.get_remote_sender_id()
        players[new_player_id] = new_player_info
        player_connected.emit(new_player_id, new_player_info)


    func _on_player_disconnected(id):
        players.erase(id)
        player_disconnected.emit(id)


    func _on_connected_ok():
        var peer_id = multiplayer.get_unique_id()
        players[peer_id] = player_info
        player_connected.emit(peer_id, player_info)


    func _on_connected_fail():
        remove_multiplayer_peer()


    func _on_server_disconnected():
        remove_multiplayer_peer()
        players.clear()
        server_disconnected.emit()

 .. code-tab:: csharp

    using Godot;

    public partial class Lobby : Node
    {
        public static Lobby Instance { get; private set; }

        // These signals can be connected to by a UI lobby scene or the game scene.
        [Signal]
        public delegate void PlayerConnectedEventHandler(int peerId, Godot.Collections.Dictionary<string, string> playerInfo);
        [Signal]
        public delegate void PlayerDisconnectedEventHandler(int peerId);
        [Signal]
        public delegate void ServerDisconnectedEventHandler();

        private const int Port = 7000;
        private const string DefaultServerIP = "127.0.0.1"; // IPv4 localhost
        private const int MaxConnections = 20;

        // This will contain player info for every player,
        // with the keys being each player's unique IDs.
        private Godot.Collections.Dictionary<long, Godot.Collections.Dictionary<string, string>> _players = new Godot.Collections.Dictionary<long, Godot.Collections.Dictionary<string, string>>();

        // This is the local player info. This should be modified locally
        // before the connection is made. It will be passed to every other peer.
        // For example, the value of "name" can be set to something the player
        // entered in a UI scene.
        private Godot.Collections.Dictionary<string, string> _playerInfo = new Godot.Collections.Dictionary<string, string>()
        {
            { "Name", "PlayerName" },
        };

        private int _playersLoaded = 0;

        public override void _Ready()
        {
            Instance = this;
            Multiplayer.PeerConnected += OnPlayerConnected;
            Multiplayer.PeerDisconnected += OnPlayerDisconnected;
            Multiplayer.ConnectedToServer += OnConnectOk;
            Multiplayer.ConnectionFailed += OnConnectionFail;
            Multiplayer.ServerDisconnected += OnServerDisconnected;
        }

        private Error JoinGame(string address = "")
        {
            if (string.IsNullOrEmpty(address))
            {
                address = DefaultServerIP;
            }

            var peer = new ENetMultiplayerPeer();
            Error error = peer.CreateClient(address, Port);

            if (error != Error.Ok)
            {
                return error;
            }

            Multiplayer.MultiplayerPeer = peer;
            return Error.Ok;
        }

        private Error CreateGame()
        {
            var peer = new ENetMultiplayerPeer();
            Error error = peer.CreateServer(Port, MaxConnections);

            if (error != Error.Ok)
            {
                return error;
            }

            Multiplayer.MultiplayerPeer = peer;
            _players[1] = _playerInfo;
            EmitSignal(SignalName.PlayerConnected, 1, _playerInfo);
            return Error.Ok;
        }

        private void RemoveMultiplayerPeer()
        {
            Multiplayer.MultiplayerPeer = null;
            _players.Clear();
        }

        // When the server decides to start the game from a UI scene,
        // do Rpc(Lobby.MethodName.LoadGame, filePath);
        [Rpc(CallLocal = true,TransferMode = MultiplayerPeer.TransferModeEnum.Reliable)]
        private void LoadGame(string gameScenePath)
        {
            GetTree().ChangeSceneToFile(gameScenePath);
        }

        // Every peer will call this when they have loaded the game scene.
        [Rpc(MultiplayerApi.RpcMode.AnyPeer,CallLocal = true,TransferMode = MultiplayerPeer.TransferModeEnum.Reliable)]
        private void PlayerLoaded()
        {
            if (Multiplayer.IsServer())
            {
                _playersLoaded += 1;
                if (_playersLoaded == _players.Count)
                {
                    GetNode<Game>("/root/Game").StartGame();
                    _playersLoaded = 0;
                }
            }
        }

        // When a peer connects, send them my player info.
        // This allows transfer of all desired data for each player, not only the unique ID.
        private void OnPlayerConnected(long id)
        {
            RpcId(id, MethodName.RegisterPlayer, _playerInfo);
        }

        [Rpc(MultiplayerApi.RpcMode.AnyPeer,TransferMode = MultiplayerPeer.TransferModeEnum.Reliable)]
        private void RegisterPlayer(Godot.Collections.Dictionary<string, string> newPlayerInfo)
        {
            int newPlayerId = Multiplayer.GetRemoteSenderId();
            _players[newPlayerId] = newPlayerInfo;
            EmitSignal(SignalName.PlayerConnected, newPlayerId, newPlayerInfo);
        }

        private void OnPlayerDisconnected(long id)
        {
            _players.Remove(id);
            EmitSignal(SignalName.PlayerDisconnected, id);
        }

        private void OnConnectOk()
        {
            int peerId = Multiplayer.GetUniqueId();
            _players[peerId] = _playerInfo;
            EmitSignal(SignalName.PlayerConnected, peerId, _playerInfo);
        }

        private void OnConnectionFail()
        {
            Multiplayer.MultiplayerPeer = null;
        }

        private void OnServerDisconnected()
        {
            Multiplayer.MultiplayerPeer = null;
            _players.Clear();
            EmitSignal(SignalName.ServerDisconnected);
        }
    }

Root node របស់ឈុតហ្គេមគួរតែមានឈ្មោះថា Game។ នៅក្នុងស្គ្រីបដែលភ្ជាប់ទៅវា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node3D # Or Node2D.



    func _ready():
        # Preconfigure game.

        Lobby.player_loaded.rpc_id(1) # Tell the server that this peer has loaded.


    # Called only on the server.
    func start_game():
        # All peers are ready to receive RPCs in this scene.

 .. code-tab:: csharp

    using Godot;

    public partial class Game : Node3D // Or Node2D.
    {
        public override void _Ready()
        {
            // Preconfigure game.

            Lobby.Instance.RpcId(1, Lobby.MethodName.PlayerLoaded); // Tell the server that this peer has loaded.
        }

        // Called only on the server.
        public void StartGame()
        {
            // All peers are ready to receive RPCs in this scene.
        }
    }

ការ Export សម្រាប់ dedicated servers
------------------------------------

នៅពេលអ្នកបានបង្កើតហ្គេម multiplayer ហើយ អ្នកប្រហែលជាចង់ export វាដើម្បីដំណើរការនៅលើ
dedicated server ដែលគ្មាន GPU។ សូមមើល
:ref:`doc_exporting_for_dedicated_servers` សម្រាប់ព័ត៌មានបន្ថែម។

.. note::

    គំរូកូដនៅលើទំព័រនេះមិនត្រូវបានរចនាឡើងដើម្បីដំណើរការលើ dedicated
    server ទេ។ អ្នកនឹងត្រូវកែប្រែពួកវាដើម្បីកុំឱ្យ server ត្រូវបានចាត់ទុកថាជា
    អ្នកលេង។ អ្នកក៏នឹងត្រូវកែប្រែយន្តការចាប់ផ្តើមហ្គេមផងដែរ ដើម្បីឱ្យ
    អ្នកលេងដំបូងដែលចូលរួមអាចចាប់ផ្តើមហ្គេមបាន។

ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ (Authentication)
-----------------------------------------

មុនពេលបង្ហោះហ្គេមរបស់អ្នកតាមអ៊ីនធឺណិតទៅកាន់ទស្សនិកជនសាធារណៈ អ្នកប្រហែលជាចង់ពិចារណាបន្ថែមការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងការពារ RPCs របស់អ្នកប្រឆាំងនឹងការចូលប្រើដោយគ្មានការអនុញ្ញាត។
អ្នកអាចប្រើប្រាស់យន្តការផ្ទៀងផ្ទាត់អត្តសញ្ញាណដែលមានស្រាប់របស់ :ref:`SceneMultiplayer <class_SceneMultiplayer>` សម្រាប់ការនេះ។

នៅលើ server៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # This goes after `multiplayer.multiplayer_peer = peer`.
    multiplayer.auth_timeout = 3
    multiplayer.auth_callback = func(peer_id: int, payload: PackedByteArray):
        var auth_data: Dictionary = JSON.parse_string(payload.get_string_from_utf8())
        # Your authentication logic (such as checking the supplied username/password against a database)

        # Tell the MultiplayerAPI that the authentication was successful
        if authentication_successful:
            multiplayer.complete_auth(peer_id)

នៅលើ client៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # This goes after `multiplayer.multiplayer_peer = peer`.
    multiplayer.auth_callback = func:
        # We have to set this on the client for the `peer_authenticating`
        # signal to emit.
        pass
    multiplayer.peer_authenticating.connect(func(peer_id: int):
            var auth_data = {
                "username": "username",
                "password": "password",
            }
            multiplayer.send_auth(1, JSON.stringify(auth_data).to_utf8_buffer())

            # Tell the MultiplayerAPI that the authentication was successful.
            multiplayer.complete_auth(peer_id)

ភ្លាមៗនៅពេលដែលវិធីសាស្ត្រ :ref:`complete_auth() <class_SceneMultiplayer_method_complete_auth>`
របស់ទាំង client និង server ត្រូវបានហៅ ការតភ្ជាប់ត្រូវបានចាត់ទុកថាបានបង្កើតឡើង ហើយ
signals ``connected_to_server`` និង ``peer_connected`` នឹងដំណើរការ។

ការរចនា multiplayer ប្រកបដោយសុវត្ថិភាព
--------------------------------------

API multiplayer កម្រិតខ្ពស់របស់ Godot ធ្វើឱ្យការបង្កើតហ្គេមបណ្តាញកាន់តែងាយស្រួល ប៉ុន្តែ
វាមិនធ្វើឱ្យតក្កវិជ្ជាលេងហ្គេម (gameplay logic) មានសុវត្ថិភាពដោយស្វ័យប្រវត្តិទេ។ សម្រាប់ហ្គេម multiplayer បែបប្រកួតប្រជែង ឬ
ដែលមានស្ថិរភាពយូរអង្វែង ចូរចាត់ទុកការបញ្ចូលទាំងអស់ពី client ថាគួរឱ្យសង្ស័យ (untrusted)។

កំហុសទូទៅមួយគឺការអនុញ្ញាតឱ្យ clients សម្រេចចិត្តដោយមានសិទ្ធិអំណាចលើស្ថានភាពហ្គេមសំខាន់ៗ
ដូចជាទីតាំងអ្នកលេង លទ្ធផលប្រយុទ្ធ ការផ្លាស់ប្តូរសារពើភ័ណ្ឌ (inventory) ឬលទ្ធផលនៃការប្រកួត។
នេះអាចធ្វើឱ្យការបន្លំកាន់តែងាយស្រួល និងបណ្តាលឱ្យមានការបាត់បង់សមកាលកម្មញឹកញាប់ជាងមុន
("desync")។

ជាទូទៅ ចូរប្រើលំនាំខាងក្រោម៖

- ប្រើតក្កវិជ្ជាដែលគ្រប់គ្រងដោយ server (server-authoritative logic) សម្រាប់ការសម្រេចចិត្តសំខាន់ៗក្នុងការលេងហ្គេម។
- ផ្ទៀងផ្ទាត់អាគុយម៉ង់ RPC មុនពេលអនុវត្តពួកវាទៅលើស្ថានភាពហ្គេម។
- ជៀសវាងការទុកចិត្តលើទីតាំង កម្មវិធីកំណត់ម៉ោង (timers) cooldowns ឬតម្លៃធនធាន
  ដែលរាយការណ៍ដោយ client ដោយគ្មានការត្រួតពិនិត្យ។
- បន្ថែមការត្រួតពិនិត្យសុវត្ថិភាព និងកម្រិតកំណត់អត្រា (rate limits) ចំពោះសកម្មភាពដែលអាចត្រូវបានកេះញឹកញាប់។

និយាយឱ្យខ្លី អ្នកគួរតែរចនាបណ្តាញរបស់អ្នកដើម្បីឱ្យ server នៅតែជា
ប្រភពនៃការពិត (source of truth) សម្រាប់ស្ថានភាពសំខាន់ៗ។

ឧទាហរណ៍ ជំនួសឱ្យការទទួលយកទីតាំងចុងក្រោយរបស់ client ដោយផ្ទាល់ សូមពិចារណា
ការផ្ញើការបញ្ចូលរបស់អ្នកលេង ឬបំណងចង់ផ្លាស់ទីទៅកាន់ authority/server បន្ទាប់មកផ្ទៀងផ្ទាត់
និងអនុវត្តលទ្ធផលនៅទីនោះ។ នេះភ្ជាប់មកជាមួយការដោះដូរមួយចំនួន (ដូចជា
ដំណើរការផ្នែក server និងភាពស្មុគស្មាញដោយសារតម្រូវការសម្រាប់ client-side
prediction) ប៉ុន្តែនឹងធ្វើឱ្យអ្នកវាយប្រហារពិបាកក្នុងការបន្លំដោយផ្ញើ
ទិន្នន័យក្លែងក្លាយ។

សូមមើល `ការជ្រើសរើសគំរូបណ្តាញត្រឹមត្រូវសម្រាប់ហ្គេម multiplayer របស់អ្នក <https://mas-bandwidth.com/choosing-the-right-network-model-for-your-multiplayer-game/>`__
សម្រាប់ព័ត៌មានបន្ថែមអំពីគំរូ multiplayer ផ្សេងៗគ្នា និងផលប៉ះពាល់សុវត្ថិភាពរបស់ពួកវា។
