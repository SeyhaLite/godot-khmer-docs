.. _doc_compiling_with_script_encryption_key:

ការចងក្រងជាមួយសោអ៊ិនគ្រីប PCK
=============================

.. highlight:: shell

ប្រអប់បញ្ចូលសម្រាប់នាំចេញ (export dialog) ផ្តល់ឱ្យអ្នកនូវជម្រើសក្នុងការអ៊ិនគ្រីបឯកសារ PCK របស់អ្នកជាមួយនឹងសោ AES 256-bit
នៅពេលចេញផ្សាយគម្រោងរបស់អ្នក។ នេះនឹងធានាថាឈុត (scenes) ស្គ្រីប
និងធនធានផ្សេងទៀតរបស់អ្នកមិនត្រូវបានរក្សាទុកជាអត្ថបទធម្មតា ហើយមិនអាចត្រូវបានលួចបំបែកដោយងាយស្រួលនោះទេ។

ជាការពិតណាស់ សោត្រូវតែរក្សាទុកនៅក្នុងឯកសារ binary ប៉ុន្តែប្រសិនបើវាត្រូវបានចងក្រង
បង្កើនប្រសិទ្ធភាព និងគ្មាននិមិត្តសញ្ញា (symbols) នោះវានឹងត្រូវការការខិតខំប្រឹងប្រែងច្រើនដើម្បីស្វែងរកវា។

ដើម្បីឱ្យវិធីនេះដំណើរការ អ្នកត្រូវបង្កើតគំរូនាំចេញ (export templates) ពីកូដប្រភព
ដោយប្រើសោដូចគ្នានោះ។

.. warning::

    វិធីនេះ **នឹងមិន** ដំណើរការទេ ប្រសិនបើអ្នកប្រើគំរូនាំចេញផ្លូវការដែលបានចងក្រងរួចជាស្រេច។
    វា **តម្រូវជាដាច់ខាត** ឱ្យអ្នកចងក្រងគំរូនាំចេញផ្ទាល់ខ្លួនរបស់អ្នក ដើម្បីប្រើការអ៊ិនគ្រីប PCK។

ជំហានម្តងមួយៗ
-------------

1. បង្កើតសោ AES 256-bit ជាទម្រង់គោលដប់ប្រាំមួយ (hexadecimal)។ អ្នកអាចប្រើប្រភេទ aes-256-cbc ពី
   `សេវាកម្មនេះ <https://asecuritysite.com/encryption/keygen>`_។

   ជាជម្រើសផ្សេងទៀត អ្នកអាចបង្កើតវាដោយខ្លួនឯងដោយប្រើឧបករណ៍បន្ទាត់ពាក្យបញ្ជា
   `OpenSSL <https://www.openssl.org/>`__៖

   ::

       openssl rand -hex 32 > godot.gdkey

   លទ្ធផលនៅក្នុង ``godot.gdkey`` គួរតែស្រដៀងនឹង៖

   ::

       # NOTE: Do not use the key below! Generate your own key instead.
       aeb1bc56aaf580cc31784e9c41551e9ed976ecba10d315db591e749f3f64890f

   អ្នកអាចបង្កើតសោដោយមិនបញ្ជូនលទ្ធផលទៅកាន់ឯកសារបានទេ ប៉ុន្តែវិធីនោះ
   អាចជួយកាត់បន្ថយហានិភ័យនៃការបែកធ្លាយសោ។

2. កំណត់សោនេះជាអថេរបរិស្ថាន (environment variable) នៅក្នុង console ដែលអ្នកនឹងប្រើដើម្បី
   ចងក្រង Godot ដូចខាងក្រោម៖

   .. tabs::
    .. code-tab:: bash Linux/macOS

       export SCRIPT_AES256_ENCRYPTION_KEY="your_generated_key"

    .. code-tab:: bat Windows (cmd)

       set SCRIPT_AES256_ENCRYPTION_KEY=your_generated_key

    .. code-tab:: bat Windows (PowerShell)

       $env:SCRIPT_AES256_ENCRYPTION_KEY="your_generated_key"

   សូមចំណាំថា ពាក្យបញ្ជាដែលបានណែនាំខាងលើ **មិន** រក្សាទុកអថេរទាំងនោះជាអចិន្ត្រៃយ៍
   ឆ្លងកាត់វគ្គ terminal ផ្សេងៗគ្នាឡើយ។

3. ចងក្រងគំរូនាំចេញ Godot ហើយកំណត់ពួកវាជាគំរូនាំចេញផ្ទាល់ខ្លួន
   នៅក្នុងជម្រើសកំណត់ការនាំចេញ។ ប្រសិនបើអថេរបរិស្ថានត្រូវបានកំណត់ត្រឹមត្រូវ
   សារខាងក្រោមនឹងត្រូវបានបង្ហាញនៅពេលចាប់ផ្តើមការចងក្រង៖

   ::

      *** IMPORTANT: Compiling Godot with custom `SCRIPT_AES256_ENCRYPTION_KEY` set as environment variable.
      *** Make sure to use templates compiled with this key when exporting a project with encryption.

4. កំណត់សោអ៊ិនគ្រីបនៅក្នុងផ្ទាំង **Encryption** នៃការកំណត់ការនាំចេញ៖

   .. image:: img/encryption_key.png

   ប្រសិនបើអ្នកនាំចេញពី :ref:`បន្ទាត់ពាក្យបញ្ជា <doc_command_line_tutorial>`
   មុនពេលនាំចេញ សូមកំណត់អថេរបរិស្ថាន ``GODOT_SCRIPT_ENCRYPTION_KEY``
   ទៅជាតម្លៃដូចគ្នានឹងតម្លៃដែលបានប្រើដើម្បីចងក្រងគំរូនាំចេញ
   (``SCRIPT_AES256_ENCRYPTION_KEY``)។

5. បន្ថែមតម្រង (filters) សម្រាប់ឯកសារ/ថតឯកសារដែលត្រូវអ៊ិនគ្រីប។ **ដោយលំនាំដើម** តម្រងរួមបញ្ចូល
   គឺទទេ ហើយ **គ្មានអ្វីនឹងត្រូវបានអ៊ិនគ្រីបឡើយ**។

6. នាំចេញគម្រោង។ ឥឡូវនេះគម្រោងគួរតែដំណើរការជាមួយនឹងឯកសារដែលបានអ៊ិនគ្រីបរួចហើយ។

ការដោះស្រាយបញ្ហា
----------------

ប្រសិនបើអ្នកទទួលបានកំហុសដូចខាងក្រោម វាមានន័យថាសោមិនត្រូវបានបញ្ចូលត្រឹមត្រូវទៅក្នុង
ការបង្កើត Godot របស់អ្នកទេ។ Godot កំពុងអ៊ិនគ្រីបឯកសារ PCK អំឡុងពេលនាំចេញ ប៉ុន្តែមិនអាចអាន
វាបាននៅពេលដំណើរការឡើយ។

::

   ERROR: open_and_parse: Condition "String::md5(md5.digest) != String::md5(md5d)" is true. Returning: ERR_FILE_CORRUPT
      At: core/io/file_access_encrypted.cpp:103
