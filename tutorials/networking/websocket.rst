.. _doc_websocket:

ការប្រើប្រាស់ WebSockets
========================

HTML5 និង WebSocket
-------------------

ពិធីការ WebSocket ត្រូវបានធ្វើឱ្យមានស្តង់ដារនៅឆ្នាំ 2011 ដោយមានគោលដៅដើមគឺអនុញ្ញាតឱ្យកម្មវិធីរុករកតាមអ៊ីនធឺណិតបង្កើតការតភ្ជាប់ដែលមានស្ថេរភាព និងទ្វេទិស (bidirectional) ជាមួយ server។
មុននោះ កម្មវិធីរុករកតាមអ៊ីនធឺណិតធ្លាប់គាំទ្រតែសំណើ HTTP ប៉ុណ្ណោះ ដែលមិនសមរម្យសម្រាប់ការទំនាក់ទំនងទ្វេទិសនោះទេ។

ពិធីការនេះផ្អែកលើសារ (message-based) និងជាឧបករណ៍ដ៏មានអានុភាពខ្លាំងដើម្បីផ្ញើការជូនដំណឹងជំរុញ (push notifications) ទៅកាន់កម្មវិធីរុករកតាមអ៊ីនធឺណិត។ វាត្រូវបានប្រើដើម្បីអនុវត្តកម្មវិធីជជែក (chats) ហ្គេមប្តូរវេន (turn-based games) និងច្រើនទៀត។ វានៅតែប្រើការតភ្ជាប់ TCP ដែលល្អសម្រាប់ភាពជឿជាក់ (reliability) ប៉ុន្តែមិនល្អសម្រាប់ latency ទេ ដូច្នេះវាមិនល្អសម្រាប់កម្មវិធីពេលវេលាជាក់ស្តែង (real-time) ដូចជា VoIP និងហ្គេមដែលមានល្បឿនលឿនឡើយ (សូមមើល :ref:`WebRTC <doc_webrtc>` សម្រាប់ករណីប្រើប្រាស់ទាំងនោះ)។

ដោយសារភាពសាមញ្ញរបស់វា ភាពឆបគ្នាទូលំទូលាយរបស់វា និងងាយស្រួលប្រើជាងការតភ្ជាប់ TCP ឆៅ WebSocket បានចាប់ផ្តើមរីកសាយភាយនៅខាងក្រៅកម្មវិធីរុករកតាមអ៊ីនធឺណិត នៅក្នុងកម្មវិធីដើម (native applications) ជាមធ្យោបាយមួយដើម្បីទំនាក់ទំនងជាមួយ network servers។

Godot គាំទ្រ WebSocket ទាំងនៅក្នុងការ export បែប native និង web។

ការប្រើប្រាស់ WebSocket នៅក្នុង Godot
-------------------------------------

WebSocket ត្រូវបានអនុវត្តនៅក្នុង Godot តាមរយៈ :ref:`WebSocketPeer <class_WebSocketPeer>`។
ការអនុវត្ត WebSocket គឺឆបគ្នាជាមួយ High-Level Multiplayer។ សូមមើល
ផ្នែកស្តីពី :ref:`high-level multiplayer <doc_high_level_multiplayer>` សម្រាប់
ព័ត៌មានលម្អិតបន្ថែម។

.. warning::

    នៅពេល export ទៅកាន់ Android ត្រូវប្រាកដថាបានបើកសិទ្ធិ ``INTERNET``
    នៅក្នុង Android export preset មុនពេល export គម្រោង ឬ
    ប្រើប្រាស់ one-click deploy។ បើមិនដូច្នោះទេ ការទំនាក់ទំនងបណ្តាញគ្រប់ប្រភេទនឹងត្រូវបាន
    រារាំងដោយ Android។

ឧទាហរណ៍ client អប្បបរមា
~~~~~~~~~~~~~~~~~~~~~~~~

ឧទាហរណ៍នេះនឹងបង្ហាញអ្នកពីរបៀបបង្កើតការតភ្ជាប់ WebSocket ទៅកាន់ remote server និងរបៀបផ្ញើ និងទទួលទិន្នន័យ។

::

    extends Node

    # The URL we will connect to.
    # Use "ws://localhost:9080" if testing with the minimal server example below.
    # `wss://` is used for secure connections,
    # while `ws://` is used for plain text (insecure) connections.
    @export var websocket_url = "wss://echo.websocket.org"

    # Our WebSocketClient instance.
    var socket = WebSocketPeer.new()


    func _ready():
        # Initiate connection to the given URL.
        var err = socket.connect_to_url(websocket_url)
        if err == OK:
            print("Connecting to %s..." % websocket_url)
            # Wait for the socket to connect.
            await get_tree().create_timer(2).timeout

            # Send data.
            print("> Sending test packet.")
            socket.send_text("Test packet")
        else:
            push_error("Unable to connect.")
            set_process(false)


    func _process(_delta):
        # Call this in `_process()` or `_physics_process()`.
        # Data transfer and state updates will only happen when calling this function.
        socket.poll()

        # get_ready_state() tells you what state the socket is in.
        var state = socket.get_ready_state()

        # `WebSocketPeer.STATE_OPEN` means the socket is connected and ready
        # to send and receive data.
        if state == WebSocketPeer.STATE_OPEN:
            while socket.get_available_packet_count():
                var packet = socket.get_packet()
                if socket.was_string_packet():
                    var packet_text = packet.get_string_from_utf8()
                    print("< Got text data from server: %s" % packet_text)
                else:
                    print("< Got binary data from server: %d bytes" % packet.size())

        # `WebSocketPeer.STATE_CLOSING` means the socket is closing.
        # It is important to keep polling for a clean close.
        elif state == WebSocketPeer.STATE_CLOSING:
            pass

        # `WebSocketPeer.STATE_CLOSED` means the connection has fully closed.
        # It is now safe to stop polling.
        elif state == WebSocketPeer.STATE_CLOSED:
            # The code will be `-1` if the disconnection was not properly notified by the remote peer.
            var code = socket.get_close_code()
            print("WebSocket closed with code: %d. Clean: %s" % [code, code != -1])
            set_process(false) # Stop processing.

នេះនឹងបោះពុម្ពអ្វីដែលស្រដៀងទៅនឹង៖

.. code:: text

    Connecting to wss://echo.websocket.org...
    < Got text data from server: Request served by 7811941c69e658
    > Sending test packet.
    < Got text data from server: Test packet

ឧទាហរណ៍ server អប្បបរមា
~~~~~~~~~~~~~~~~~~~~~~~~

ឧទាហរណ៍នេះនឹងបង្ហាញអ្នកពីរបៀបបង្កើត WebSocket server ដែលស្តាប់ការតភ្ជាប់ពីចម្ងាយ និងរបៀបផ្ញើ និងទទួលទិន្នន័យ។

::

    extends Node

    # The port we will listen to.
    const PORT = 9080

    # Our TCP Server instance.
    var _tcp_server = TCPServer.new()

    # Our connected peers list.
    var _peers: Dictionary[int, WebSocketPeer] = {}

    var last_peer_id := 1


    func _ready():
        # Start listening on the given port.
        var err = _tcp_server.listen(PORT)
        if err == OK:
            print("Server started.")
        else:
            push_error("Unable to start server.")
            set_process(false)


    func _process(_delta):
        while _tcp_server.is_connection_available():
            last_peer_id += 1
            print("+ Peer %d connected." % last_peer_id)
            var ws = WebSocketPeer.new()
            ws.accept_stream(_tcp_server.take_connection())
            _peers[last_peer_id] = ws

        # Iterate over all connected peers using "keys()" so we can erase in the loop
        for peer_id in _peers.keys():
            var peer = _peers[peer_id]

            peer.poll()

            var peer_state = peer.get_ready_state()
            if peer_state == WebSocketPeer.STATE_OPEN:
                while peer.get_available_packet_count():
                    var packet = peer.get_packet()
                    if peer.was_string_packet():
                        var packet_text = packet.get_string_from_utf8()
                        print("< Got text data from peer %d: %s ... echoing" % [peer_id, packet_text])
                        # Echo the packet back.
                        peer.send_text(packet_text)
                    else:
                        print("< Got binary data from peer %d: %d ... echoing" % [peer_id, packet.size()])
                        # Echo the packet back.
                        peer.send(packet)
            elif peer_state == WebSocketPeer.STATE_CLOSED:
                # Remove the disconnected peer.
                _peers.erase(peer_id)
                var code = peer.get_close_code()
                var reason = peer.get_close_reason()
                print("- Peer %s closed with code: %d, reason %s. Clean: %s" % [peer_id, code, reason, code != -1])


នៅពេល client ភ្ជាប់ នេះនឹងបោះពុម្ពអ្វីដែលស្រដៀងទៅនឹងនេះ៖

.. code:: text

    Server started.
    + Peer 2 connected.
    < Got text data from peer 2: Test packet ... echoing

គម្រោងសាកល្បងជជែកកម្រិតខ្ពស់
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

គម្រោងសាកល្បងជជែកកម្រិតខ្ពស់ជាងមុន ដែលអាចជ្រើសរើសប្រើ multiplayer mid-level
abstraction និងគម្រោងសាកល្បង high-level multiplayer មាននៅក្នុង
`គម្រោងសាកល្បង godot <https://github.com/godotengine/godot-demo-projects>`_
នៅក្រោម ``networking/websocket_chat`` និង ``networking/websocket_multiplayer``។
