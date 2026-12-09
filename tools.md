# Инструменты по задачам

У каждой задачи от трёх до семи инструментов и бюджет в десять вызовов. Ниже приведены имена, описания и параметры из серверных схем. Список инструментов упорядочен по алфавиту. Описания доступны агенту также в поле `tools` при получении задачи.

Типы параметров соответствуют JSON. Знак `?` после имени означает необязательный параметр. Полная JSON Schema инструмента приходит в поле `parameters`.

## task-001

[Вопрос 1](questions.md#task-001)

### `biographical_info_retriever`

An advanced tool designed to retrieve detailed biographical and genealogical information about individuals, focusing on a wide range of familial relationships and additional data points such as birth and death dates, with customizable search parameters.

`individual_name` (string), `relationship_type?` (string), `data_source?` (string), `output_format?` (string), `time_period?` (object), `additional_data_points?` (array)

### `composer_lookup`

An advanced tool designed to find the composer of a given musical work. It searches a comprehensive database of musical compositions and returns detailed information about the composer and the specified title.

`title` (string), `case_sensitive?` (boolean), `fuzzy_search?` (boolean), `genre_filter?` (string), `composer_nationality?` (string), `year_of_creation?` (integer), `return_additional_info?` (boolean)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports various name formats, can handle names with multiple parts, and considers cultural and structural nuances.

`full_name` (string), `delimiter?` (string), `cultural_context?` (string), `include_titles?` (boolean), `include_suffixes?` (boolean), `middle_name_handling?` (string)

### `first_letter_extractor_v2`

An enhanced tool designed to extract the first letter from a given string or each word in a multi-word string, accommodating names with special characters and providing options for different output formats, including error handling for invalid inputs.

`name` (string), `case_sensitive?` (boolean), `output_format?` (string), `multi_word?` (boolean), `error_handling?` (string)

## task-002

[Вопрос 2](questions.md#task-002)

### `advanced_consonant_counter`

An enhanced tool for counting consonants in a given string, supporting multi-language input, custom character sets, and detailed count statistics. It offers advanced options to customize the input, ignore specific characters or positions, and toggle case sensitivity.

`input` (string), `ignore_characters?` (array), `ignore_position?` (array), `case_sensitive?` (boolean), `language?` (string), `custom_consonants?` (array), `detailed_statistics?` (boolean)

### `architect_finder`

An advanced tool designed to identify the architect of a specified building by querying architectural databases. It supports comprehensive search functionalities, handling partial or varied input data, and offers enhanced output customization.

`building_name` (string), `location` (string), `building_type?` (string), `output_format?` (string), `architectural_style?` (string), `construction_year?` (integer)

### `difference_calculator`

An advanced tool for calculating the difference between two numbers. It supports various numerical inputs, including integers, floats, and complex numbers, and provides options for output customization, including absolute and percentage differences.

`number1` (number), `number2` (number), `absolute_difference?` (boolean), `percentage_difference?` (boolean), `output_format?` (string), `error_handling?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports various cultural naming conventions, handles special characters, and offers options for prefix and suffix management.

`full_name` (string), `ignore_middle_names?` (boolean), `case_sensitive?` (boolean), `handle_prefixes?` (boolean), `handle_suffixes?` (boolean), `cultural_format?` (string)

### `relationship_finder`

An advanced tool designed to find and analyze familial relationships between individuals. It can search through structured datasets to identify siblings, parents, children, spouses, extended family members, and other relatives, with enhanced precision and flexibility.

`individual_name` (string), `relationship_type?` (string), `data_source` (string), `name_variations?` (boolean), `max_results?` (integer), `date_range?` (object), `location_filter?` (string), `confidence_threshold?` (number)

### `vowel_counter_plus`

An enhanced tool for counting vowels in one or more strings. It offers advanced options for case sensitivity, specific vowel selection, detailed output customization, and batch processing.

`inputs` (array), `case_sensitive?` (boolean), `specific_vowels?` (array), `output_format?` (string), `batch_processing?` (boolean)

## task-003

[Вопрос 3](questions.md#task-003)

### `biographical_data_retriever`

An advanced tool designed to retrieve comprehensive biographical information for specified individuals, including birth year, place of birth, and notable achievements. It supports flexible name matching, multiple data sources, and can handle queries for various historical and contemporary figures.

`name` (string), `data_sources` (array), `match_type?` (string), `output_format?` (string), `include_fields?` (array)

### `digit_product_calculator`

An advanced tool designed to calculate the product of the digits of a given year. It supports any year from 1 to 9999, offers detailed output customization, and provides additional options for output formats and verbosity.

`year` (integer), `output_format?` (string), `verbosity?` (string), `include_zero_handling?` (boolean)

### `historical_association_finder`

An advanced tool designed to find and analyze associations between historical figures and specific events or projects. It queries an extensive database of historical records to identify collaborations, experiments, or other types of interactions involving the specified individuals. The tool offers enhanced search capabilities and output customization options.

`figure_name` (string), `event_name` (string), `time_period?` (string), `output_format?` (string), `geographical_location?` (string), `association_type?` (string)

## task-004

[Вопрос 4](questions.md#task-004)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string, supporting complex name formats and offering extensive customization options to handle diverse cultural naming conventions.

`full_name` (string), `delimiter?` (array), `handle_single_name?` (boolean), `output_format?` (string), `include_middle_name?` (boolean), `handle_prefixes?` (boolean), `handle_suffixes?` (boolean)

### `genealogy_query`

An advanced tool for querying genealogical information, designed to identify parental and other familial relationships of historical figures. It supports various input formats, provides options for handling name variations, incomplete data, and multiple data sources, and includes advanced filtering options.

`figure_name` (string), `name_variations?` (array), `data_sources` (array), `handle_missing_data?` (boolean), `relationship_type?` (string), `date_range?` (object)

### `historical_genealogy_lookup`

An advanced tool designed to query historical databases to find detailed genealogical information about historical figures, including identifying parents, siblings, children, and other relatives, with enhanced search parameters for improved accuracy.

`name` (string), `relationship?` (string), `historical_context?` (string), `name_variations?` (array), `geographical_location?` (string), `data_sources?` (array), `certainty_level?` (string)

### `syllable_counter`

An advanced tool for counting syllables in words or names, accommodating a wide range of linguistic nuances. It supports multiple languages, advanced phonetic rules, and user-defined pronunciation exceptions, providing detailed syllable breakdowns.

`input` (string), `language?` (string), `consider_diphthongs?` (boolean), `ignore_silent_vowels?` (boolean), `advanced_phonetics?` (boolean), `user_defined_exceptions?` (array), `compound_word_handling?` (boolean), `detailed_breakdown?` (boolean)

## task-005

[Вопрос 5](questions.md#task-005)

### `calculate_difference`

An advanced tool for calculating the difference between two numbers. It supports basic arithmetic operations, offers precision control, handles various numerical inputs, and provides options for output format and error handling.

`number1` (number), `number2` (number), `output_format?` (string), `precision?` (integer), `handle_negative?` (boolean), `error_handling?` (string)

### `character_counter`

An advanced tool for counting characters in one or more strings, with options to include or exclude special characters, accents, and specific character types, while offering flexible output formats.

`input` (array), `include_special_characters?` (boolean), `output_format?` (string), `case_sensitive?` (boolean), `character_types?` (array)

### `extract_first_name`

A versatile tool designed to extract the first name from a full name string. It accommodates various name formats, including international names, and provides options for customization such as handling middle names, suffixes, and prefixes.

`full_name` (string), `delimiter?` (string), `ignore_prefixes?` (boolean), `output_format?` (string), `handle_middle_names?` (boolean), `ignore_suffixes?` (boolean), `international_support?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports various naming conventions, including multi-part and international names, and offers extensive customization options.

`full_name` (string), `ignore_suffixes?` (boolean), `name_delimiter?` (string), `case_sensitive?` (boolean), `handle_special_characters?` (boolean), `multi_part_last_name?` (boolean), `international_format?` (boolean)

### `family_relationship_finder`

An advanced tool designed to find familial relationships, including parent-child, sibling, and grandparent connections, within a given dataset. It can handle queries about various individuals and provide accurate results based on available genealogical data, with enhanced disambiguation features and reliability scoring.

`individual_name` (string), `relationship_type?` (string), `additional_info?` (object), `confidence_score?` (number)

### `film_director_lookup`

An advanced tool for retrieving detailed information about the director(s) of a specified film. It supports queries for various films, managing cases with multiple directors, similar titles, and additional filtering options such as genre and country of origin.

`film_title` (string), `year?` (integer), `multiple_directors_handling?` (string), `director_role?` (string), `genre?` (string), `country_of_origin?` (string)

### `string_length_counter`

An advanced tool for counting the number of characters in a string. It offers options to ignore specific characters, positions, or character types, supports case sensitivity, and provides multiple output formats including detailed breakdowns.

`input` (string), `ignore_characters?` (array), `ignore_position?` (array), `ignore_character_types?` (array), `case_sensitive?` (boolean), `output_format?` (string)

## task-006

[Вопрос 6](questions.md#task-006)

### `count_repeated_characters`

An advanced tool designed to count the number of repeated characters in a given string. It offers options for case sensitivity, character type filtering, repetition threshold, and output customization.

`input` (string), `case_sensitive?` (boolean), `character_types?` (array), `repetition_threshold?` (integer), `output_format?` (string)

### `extract_last_name`

An advanced tool for extracting the last name from a full name string. It supports various naming conventions, can handle names with multiple components, and provides options for detailed output.

`full_name` (string), `naming_convention` (string), `include_middle_names?` (boolean), `output_format?` (string), `case_sensitive?` (boolean)

### `genealogy_search`

An advanced tool for searching genealogical data to find relationships between historical figures. It supports queries for various familial connections, including extended family and historical context filtering.

`individual_name` (string), `relationship_type` (string), `historical_context?` (object), `data_source?` (array), `filter_criteria?` (object)

### `historical_relationship_finder`

An advanced tool designed to find relationships of historical figures, focusing on identifying various types of relationships such as spouses, parents, children, and siblings. It accesses a comprehensive database of historical records and provides flexible querying options, including advanced filtering by time period, geographical context, and data source preferences.

`figure_name` (string), `relationship_type?` (string), `name_variants?` (boolean), `time_period?` (object), `geographical_context?` (string), `data_source?` (string)

## task-007

[Вопрос 7](questions.md#task-007)

### `extract_last_name`

An advanced tool designed to extract the last name from a given full name. It supports a wide range of name formats, including international variations, and handles complex cases such as multiple middle names, suffixes, and special characters. The tool offers enhanced flexibility with customizable delimiters and format recognition.

`full_name` (string), `name_format?` (string), `delimiter?` (string), `middle_name_handling?` (string), `suffix_handling?` (string)

### `extract_name_components`

A comprehensive tool designed to extract components of a name (first name, middle name, last name, prefix, suffix) from a given full name string. It handles various name formats and offers extensive customization options.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `output_format?` (string), `include_middle_name?` (boolean), `include_suffix?` (boolean), `include_prefix?` (boolean)

### `family_relationship_finder`

An advanced tool designed to find a wide range of familial relationships, including parent-child, sibling, and extended family connections, for notable individuals. It accesses multiple databases of biographical information to provide comprehensive and accurate answers.

`individual_name` (string), `relationship_type?` (string), `data_source?` (string), `time_period?` (string), `include_extended_family?` (boolean)

### `first_letter_extractor`

An advanced tool designed to extract the first letter from a given string or from each word within a string. It handles various string types and includes options to manage special cases, numeric characters, and default values.

`input` (string), `case_sensitive?` (boolean), `ignore_special_characters?` (boolean), `extract_from_each_word?` (boolean), `include_numeric?` (boolean), `default_character?` (string)

### `get_last_letter`

An advanced tool designed to extract the last letter of a given string. It handles various input scenarios, including empty strings and special characters, and offers multiple output customization options.

`name` (string), `output_format?` (string), `ignore_whitespace?` (boolean), `case_sensitive?` (boolean)

### `movie_cast_lookup`

An advanced tool designed to search for and retrieve detailed cast information for movies, allowing for refined searches based on specific characters, actors, release year, and director, with enhanced output customization options.

`movie_title` (string), `character_name` (string), `actor_name?` (string), `release_year?` (integer), `director_name?` (string), `fuzzy_search?` (boolean), `output_format?` (string)

### `string_concatenator`

An advanced tool for concatenating multiple strings with enhanced options for separators, output formats, trimming, and handling null values.

`strings` (array), `separator?` (string), `output_format?` (string), `trim_whitespace?` (boolean), `handle_null?` (string)

## task-008

[Вопрос 8](questions.md#task-008)

### `extract_last_name`

A versatile tool designed to extract the last name from a full name string. It can handle names with multiple parts, including prefixes, suffixes, and middle names, and provides extensive customization options.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `output_format?` (string), `include_prefix?` (boolean), `include_suffix?` (boolean), `middle_name_handling?` (string)

### `family_relationship_finder`

An advanced tool designed to find familial relationships for given individuals, including parentage, siblings, and extended family. It accesses diverse genealogical data sources to provide comprehensive relationship information.

`individual_name` (string), `relationship_type` (string), `data_source` (string), `output_format?` (string), `search_depth?` (integer), `filter_criteria?` (object)

### `last_letter_extractor_v2`

An advanced tool designed to extract the last letter from a given string or set of strings. It includes enhanced options for handling special cases, multilingual support, and customizable output.

`input` (array), `ignore_special_characters?` (boolean), `output_format?` (string), `multilingual_support?` (boolean), `error_handling?` (string), `include_numbers?` (boolean)

### `sports_figure_relationships`

An advanced tool designed to retrieve detailed familial relationships of sports figures from a structured dataset. It allows users to specify the sports figure, the type of relationship, and additional querying options for more precise results.

`sports_figure_name` (string), `relationship_type` (string), `name_variants?` (boolean), `fuzzy_search?` (boolean), `relationship_depth?` (integer)

## task-009

[Вопрос 9](questions.md#task-009)

### `athlete_draft_info`

An advanced tool for retrieving comprehensive draft information for athletes across various sports. It accesses sports databases to provide accurate, up-to-date, and detailed draft details.

`athlete_name` (string), `sport` (string), `year_range?` (array), `output_format?` (string), `draft_position?` (integer), `team?` (string), `round?` (integer), `league_filter?` (string)

### `closest_palindrome_finder`

An advanced tool designed to find the closest palindrome number to a given input. It offers customizable search directions, handles equidistant palindromes with user preferences, and includes additional options for search range and output detail.

`input_number` (integer), `search_direction?` (string), `equidistant_preference?` (string), `search_range_limit?` (integer), `output_detail?` (string)

### `sports_family_query`

An advanced tool designed to query familial relationships of sports figures, with expanded capabilities to include various relationship types and additional player details. It can handle queries for sports figures across different teams, leagues, and nationalities.

`player_name` (string), `team_name` (string), `relationship_type?` (string), `draft_round?` (integer), `player_position?` (string), `league?` (string), `nationality?` (string)

## task-010

[Вопрос 10](questions.md#task-010)

### `contribution_finder`

An advanced tool designed to identify magazine contributions by a specific individual, with enhanced filtering options by genre, contributor name, publication date, and magazine title.

`contributor_name` (string), `genre?` (string), `publication_date?` (string), `magazine_title?` (string), `output_format?` (string)

### `digit_sum_calculator`

An enhanced tool for calculating the sum of the digits of various numerical inputs. It supports multiple output formats and can handle different types of numbers, including integers and floating-point numbers. Additional parameters allow for customization of the calculation process.

`number` (number), `output_format?` (string), `include_decimal?` (boolean), `base?` (integer)

### `historical_event_finder`

An advanced tool designed to retrieve the year of occurrence for specified historical events or the start of entities. It offers extensive options for specifying the type of entity, applying multiple filtering criteria, and choosing the output format. The tool is ideal for researchers and enthusiasts seeking detailed historical data.

`event_name` (string), `entity_type?` (string), `additional_filters?` (object), `output_format?` (string)

## task-011

[Вопрос 11](questions.md#task-011)

### `enhanced_alphabetical_sorter`

An advanced tool for sorting the letters of input strings alphabetically. It offers enhanced options for handling case sensitivity, non-alphabetic characters, and provides additional sorting criteria and output formats.

`input` (array), `case_sensitive?` (boolean), `ignore_non_alphabetic?` (boolean), `sort_order?` (string), `output_format?` (string), `group_by_case?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It handles a wide range of naming conventions, including titles, suffixes, and compound last names, while considering cultural contexts and edge cases.

`full_name` (string), `delimiter?` (string), `cultural_context?` (string), `include_titles?` (boolean), `include_suffixes?` (boolean), `handle_compound_last_names?` (boolean)

### `genealogy_query`

An advanced tool designed to query detailed genealogical information about historical figures, providing comprehensive details about familial relationships, including extended family and temporal context.

`individual_name` (string), `relationship_type` (string), `name_variants?` (boolean), `output_format?` (string), `time_period?` (string), `location_filter?` (string)

### `historical_relationship_finder`

An advanced tool for discovering familial and social relationships of historical figures. It accesses multiple historical databases to retrieve comprehensive genealogical and social information, supporting queries about parents, siblings, children, spouses, and other relatives, as well as notable acquaintances and mentors.

`figure_name` (string), `relationship_type` (string), `historical_context?` (string), `data_source?` (string), `date_range?` (string), `location?` (string)

## task-012

[Вопрос 12](questions.md#task-012)

### `enhanced_day_of_week_calculator`

An advanced tool designed to calculate the day of the week for any given date. It supports a wide range of historical and modern calendar systems, accounts for leap years, and the transition from the Julian to the Gregorian calendar. It also provides flexible output options and additional parameters for enhanced usability.

`date` (string), `calendar_system?` (string), `output_format?` (string), `timezone?` (string), `locale?` (string)

### `genealogy_query`

An advanced tool for querying genealogical information about historical figures. It provides options for specifying various types of relationships, handles variations in names and titles, and allows for detailed historical context specification.

`person_name` (string), `relationship_type?` (string), `historical_context?` (object), `output_format?` (string)

### `historical_figure_info`

An advanced tool for retrieving detailed historical information about notable figures, including dates of birth and death, titles, occupations, notable works, associated events, and other relevant details.

`name` (string), `information_type` (string), `region?` (string), `time_period?` (string), `occupation?` (string), `notable_works?` (array), `associated_events?` (array)

## task-013

[Вопрос 13](questions.md#task-013)

### `author_lookup`

An advanced tool for retrieving the author or contributors of a given work. It supports a wider range of work types and provides enhanced options for handling title variations, ambiguities, and additional search criteria.

`title` (string), `work_type?` (string), `fuzzy_search?` (boolean), `language?` (string), `publication_year?` (integer), `genre?` (string), `contributors?` (boolean)

### `enhanced_family_relationship_finder`

An advanced tool for retrieving comprehensive familial relationship information for a specified individual. It supports detailed queries about immediate and extended family members, including children, parents, siblings, spouses, and other relatives, with options for filtering by age, location, and relationship status.

`individual_name` (string), `relationship_type` (string), `include_extended_family?` (boolean), `age_filter?` (object), `location_filter?` (string), `relationship_status?` (string)

### `extract_first_name`

An advanced tool for extracting the first name from a full name string. It supports various name formats, including those with prefixes, middle names, and suffixes, and provides options for extensive customization.

`full_name` (string), `delimiter?` (string), `output_format?` (string), `include_prefix?` (boolean), `include_middle_name?` (boolean), `include_suffix?` (boolean)

## task-014

[Вопрос 14](questions.md#task-014)

### `alphabetical_sorter`

An advanced tool designed to sort the letters of a given string in alphabetical order with enhanced customization options. It can handle various input strings and provides flexible sorting configurations.

`input_string` (string), `ignore_case?` (boolean), `remove_non_alpha?` (boolean), `output_format?` (string), `sort_direction?` (string), `handle_diacritics?` (boolean), `character_set?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It handles various name formats, special characters, and locale-specific naming conventions, with options for nickname extraction and output customization.

`full_name` (string), `name_format?` (string), `case_sensitive?` (boolean), `locale?` (string), `extract_nickname?` (boolean), `output_format?` (string)

### `geo_link_finder`

An advanced tool designed to find and analyze geographical links between multiple locations, such as gardens, parks, and other landmarks. It provides detailed information about the connections, supports complex geographical queries, and offers enhanced customization options.

`locations` (array), `connection_type` (string), `data_source` (string), `output_format?` (string), `search_radius?` (number), `time_period?` (string)

### `historical_figure_lookup`

An advanced tool for retrieving comprehensive information about historical figures associated with the design and construction of landmarks. It provides detailed insights into the roles, contributions, and biographical details of these figures, along with contextual historical information.

`landmark_name` (string), `time_period?` (object), `output_format?` (string), `figure_role?` (string)

## task-015

[Вопрос 15](questions.md#task-015)

### `char_to_binary`

An enhanced tool for converting characters into their binary representation, supporting various encoding formats, output styles, and additional features such as batch processing and customizable bit length.

`character` (string), `encoding?` (string), `output_format?` (string), `bit_length?` (integer), `error_handling?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports a wide range of name formats and structures, including titles and suffixes, and offers flexibility for different cultural naming conventions.

`full_name` (string), `name_format?` (string), `ignore_middle_names?` (boolean), `output_format?` (string), `include_titles?` (boolean), `include_suffixes?` (boolean), `custom_format_rules?` (array)

### `extract_last_character_v2`

An enhanced tool designed to extract the last character from a given string. It offers expanded options for handling edge cases, customizing the output format, and additional functionalities such as trimming whitespace and case conversion.

`input` (string), `output_format?` (string), `handle_empty?` (string), `trim_whitespace?` (boolean), `case_conversion?` (string)

### `film_director_lookup`

An advanced tool designed to retrieve the director of specified films. It can handle queries for multiple films and provide a wide range of additional information if needed.

`film_titles` (array), `include_additional_info?` (object), `exact_match?` (boolean), `fuzzy_match_threshold?` (number)

### `relationship_query`

An advanced tool for querying personal relationships, designed to identify various types of relationships for a given individual. It accesses a comprehensive dataset to provide accurate and up-to-date information.

`individual_name` (string), `relationship_type` (string), `data_source?` (string), `output_format?` (string), `relationship_status?` (string), `date_range?` (object)

## task-016

[Вопрос 16](questions.md#task-016)

### `election_opponent_finder`

A comprehensive tool designed to identify political opponents in historical elections. It provides detailed information on election candidates, differentiating between primary and general elections, and allows for filtering by geographical location, party affiliation, and election round.

`candidate_name` (string), `election_year?` (integer), `election_type?` (string), `output_format?` (string), `geographical_location?` (string), `party_affiliation?` (string), `election_round?` (integer)

### `enhanced_character_counter`

An advanced tool for counting occurrences of specific characters in a collection of strings. It supports a larger number of strings, multiple characters, and offers enhanced output customization options.

`input` (array), `characters` (array), `case_sensitive?` (boolean), `output_format?` (string), `aggregate_results?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It handles names with multiple parts, including prefixes, suffixes, and middle names, and provides extensive customization options.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `output_format?` (string), `include_prefixes?` (boolean), `include_suffixes?` (boolean), `handle_middle_names?` (boolean), `international_support?` (boolean)

### `family_relationship_finder`

An advanced tool designed to find various family relationships, including parent-child, sibling, and extended family connections, from a given dataset of biographical information. It supports complex queries and diverse data sources.

`individual_name` (string), `relationship_type?` (string), `data_source` (string), `name_format?` (string), `output_format?` (string), `date_range?` (object), `include_deceased?` (boolean)

## task-017

[Вопрос 17](questions.md#task-017)

### `cross_reference_media_titles`

An enhanced tool designed to cross-reference titles across various media types, including music albums, films, and books. It searches for shared titles and provides detailed contextual information, such as genre and language.

`album_artist` (string), `album_number` (integer), `release_year?` (integer), `media_type` (array), `output_details?` (boolean), `genre?` (string), `language?` (string)

### `distinct_combinations`

A versatile tool designed to calculate distinct combinations of specified length from a given string. It ensures each combination is unique and can handle various string lengths, character repetitions, and additional filtering options.

`input_string` (string), `combination_length?` (integer), `case_sensitive?` (boolean), `output_format?` (string), `include_characters?` (string), `exclude_characters?` (string), `character_type_filter?` (string)

### `extract_first_name`

An advanced tool for extracting the first name from a full name string. It supports various name formats, delimiters, and complex name structures, ensuring accurate extraction even with middle names, initials, and titles.

`full_name` (string), `delimiter?` (string), `handle_prefixes?` (boolean), `handle_suffixes?` (boolean), `handle_middle_names?` (boolean), `case_sensitive?` (boolean)

### `film_director_lookup`

An advanced tool designed to find the director of a given film title, with enhanced search capabilities and output options. It searches through a comprehensive film database to provide accurate and quick results, accommodating various user preferences.

`film_title` (string), `case_sensitive?` (boolean), `exact_match?` (boolean), `output_format?` (string), `release_year?` (integer), `genre?` (string), `include_awards?` (boolean)

## task-018

[Вопрос 18](questions.md#task-018)

### `ascii_lookup_plus`

An enhanced tool for retrieving ASCII codes and additional character information for given characters. It supports batch processing, customizable output formats, and advanced error handling.

`characters` (array), `output_format?` (string), `handle_invalid?` (string), `include_details?` (boolean)

### `character_extractor_v2`

An enhanced tool for extracting specific characters from strings based on their position. It now supports multiple positions, negative indexing, and additional options for case sensitivity and whitespace trimming, providing greater flexibility for diverse use cases.

`input` (string), `position` (string), `custom_index?` (integer), `indices?` (array), `case_sensitive?` (boolean), `trim_whitespace?` (boolean)

### `extract_last_name`

A sophisticated tool designed to extract the last name from a full name string. It supports various name formats, handles special characters, multiple name parts, and considers cultural variations in name order.

`full_name` (string), `name_delimiter?` (string), `consider_prefix_suffix?` (boolean), `handle_compound_last_names?` (boolean), `cultural_name_order?` (string), `include_middle_names?` (boolean)

### `historical_genealogy_lookup`

An advanced tool designed to retrieve comprehensive genealogical information about historical figures, including parentage, birth and death dates, notable achievements, relationships with other figures, and related historical context.

`name` (string), `name_variations?` (array), `contextual_information?` (boolean), `language?` (string), `birth_date?` (boolean), `death_date?` (boolean), `notable_achievements?` (boolean), `relationships?` (boolean)

### `historical_genealogy_query`

An advanced tool designed to query historical databases for genealogical information, capable of identifying familial relationships such as parentage, siblings, and descendants, with enhanced filtering and output options.

`figure_name` (string), `time_period?` (string), `region?` (string), `name_variations?` (array), `relationship_type?` (string), `data_source?` (string), `reliability_score?` (integer), `output_format?` (string)

## task-019

[Вопрос 19](questions.md#task-019)

### `character_counter`

An advanced tool for counting occurrences of specific characters in strings. It offers options for case sensitivity, output customization, and additional features like multi-character counting, range specification, and ignoring certain characters.

`input` (string), `characters` (array), `case_sensitive?` (boolean), `output_format?` (string), `range?` (object), `ignore_characters?` (array)

### `enhanced_publication_info_retriever`

An advanced tool designed to retrieve comprehensive information about publications, including publisher, author, publication date, and additional metadata. It supports sophisticated search options to handle ambiguous or similar titles and offers enhanced filtering and sorting capabilities.

`title` (string), `author?` (string), `publication_year?` (integer), `exact_match?` (boolean), `publisher?` (string), `language?` (string), `sort_by?` (string), `include_metadata?` (boolean)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports various name formats, delimiters, and additional options for handling prefixes, suffixes, and international naming conventions, making it highly adaptable for diverse use cases.

`full_name` (string), `delimiter?` (string), `handle_prefixes?` (boolean), `handle_suffixes?` (boolean), `locale?` (string)

### `founder_lookup`

An advanced tool for identifying the founders of organizations. It accesses an extensive database to provide precise information about the founders of various entities, with enhanced search capabilities and customizable output options.

`organization_name` (string), `include_details?` (boolean), `output_format?` (string), `founder_role?` (string), `establishment_year?` (integer), `location?` (string)

## task-020

[Вопрос 20](questions.md#task-020)

### `char_to_binary`

An advanced tool for converting characters into their binary representation. It supports multiple characters, various character encodings, and allows extensive customization of the binary output format.

`characters` (string), `bit_length?` (integer), `output_format?` (string), `encoding?` (string), `delimiter?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports various name formats, special characters, and international naming conventions. The tool offers enhanced flexibility in delimiter usage and case sensitivity options.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `handle_prefixes?` (boolean), `handle_suffixes?` (boolean), `international_support?` (boolean)

### `family_relationship_finder`

An advanced tool designed to find and analyze familial relationships for a given individual. It accesses a comprehensive genealogical database to return detailed information about specified relationships, including extended family and historical context.

`individual_name` (string), `relationship_type?` (string), `include_additional_info?` (boolean), `generation_depth?` (integer), `historical_context?` (boolean)

### `film_director_lookup`

An advanced tool for retrieving information about films, including the director(s) of a specified film. It supports queries for various films, can handle different title variations, and allows for searches by director to find all films directed by a specific individual.

`film_title` (string), `language?` (string), `year?` (integer), `country?` (string), `director_name?` (string)

### `first_letter_extractor`

An advanced tool for extracting the first letter or specified character from given names or strings. It supports multiple inputs, offers options for case sensitivity, character position selection, special character handling, and provides extensive output customization.

`names` (array), `case_sensitive?` (boolean), `character_position?` (integer), `handle_special_characters?` (boolean), `output_format?` (string)

## task-021

[Вопрос 21](questions.md#task-021)

### `closest_palindrome_finder`

A versatile tool designed to find the closest palindrome to a given integer. It efficiently checks numbers above and below the input to determine the nearest palindrome, with options for numeric or alphanumeric palindromes, and customizable search parameters.

`input_number` (integer), `search_range?` (integer), `return_both?` (boolean), `palindrome_type?` (string), `search_direction?` (string), `range_increment?` (integer)

### `historical_event_finder`

An advanced tool designed to retrieve specific dates or timeframes for a wide range of historical events, with enhanced capabilities for filtering and output customization, particularly related to political parties, wars, treaties, and revolutions.

`event_name` (string), `country` (string), `event_type` (string), `output_format?` (string), `time_period?` (string), `significance_level?` (string)

### `political_affiliation_finder`

An advanced tool designed to find the political party affiliation of historical or contemporary figures. It searches through an extensive database of political figures, accommodating diverse political systems and affiliations, and retrieves detailed information with improved accuracy.

`name` (string), `region?` (string), `time_period?` (string), `name_variations?` (array), `political_system?` (string), `affiliation_accuracy?` (number), `additional_context?` (array)

## task-022

[Вопрос 22](questions.md#task-022)

### `advanced_arithmetic`

An enhanced tool for performing a wide range of arithmetic operations on multiple numbers. It supports addition, subtraction, multiplication, division, exponentiation, modulus, and root calculations, providing comprehensive functionality for various mathematical queries. The tool also includes precision control and robust error handling.

`numbers` (array), `operation` (string), `precision?` (integer)

### `character_counter`

An advanced tool for counting characters in a given string, offering options to ignore specific characters, positions, or character types, with customizable output formats.

`input` (string), `ignore_characters?` (array), `ignore_whitespace?` (boolean), `case_sensitive?` (boolean), `count_types?` (array), `output_format?` (string)

### `election_opponent_finder`

An advanced tool designed to retrieve comprehensive information about political opponents in elections. It provides detailed insights into candidates, election years, outcomes, party affiliations, and regions, and is adaptable to various queries about political figures.

`political_figure` (string), `election_year?` (integer), `election_type?` (string), `party_affiliation?` (string), `region?` (string), `outcome?` (string)

### `enhanced_family_relationship_query`

An advanced tool designed to retrieve comprehensive family relationship information. It supports querying various types of relationships and offers enhanced data retrieval and output customization options.

`individual_name` (string), `relationship_type` (string), `data_source` (string), `output_format?` (string), `include_details?` (boolean), `max_results?` (integer)

### `extract_first_name`

An advanced tool designed to extract the first name from a given full name string. It supports a wide range of name formats, including those with titles and suffixes, and provides options to customize the extraction process. The tool is capable of handling hyphenated names, different delimiters, and can output the first name in various formats.

`full_name` (string), `delimiter?` (string), `handle_hyphenated?` (boolean), `output_format?` (string), `ignore_titles?` (boolean), `ignore_suffixes?` (boolean), `case_sensitive?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports names with multiple parts, customizable formats, and various cultural naming conventions. The tool can handle suffixes, delimiters, and case sensitivity settings.

`full_name` (string), `ignore_suffixes?` (boolean), `output_format?` (string), `cultural_convention?` (string), `delimiter?` (string), `case_sensitive?` (boolean)

### `letter_counter`

An advanced tool for counting letters in given names or strings. It offers extensive customization options, including ignoring specific characters or positions, case sensitivity, and counting specific types of characters like vowels or consonants. The tool also provides flexible output formats.

`input` (array), `ignore_characters?` (array), `ignore_position?` (array), `case_sensitive?` (boolean), `character_type?` (string), `output_format?` (string)

## task-023

[Вопрос 23](questions.md#task-023)

### `biographical_relationship_finder`

An advanced tool designed to find and retrieve detailed relational biographical information, such as spouses, parents, children, and siblings, for given individuals. It is capable of searching through extensive databases of notable figures and returning comprehensive relationship data with enhanced filtering options.

`person_name` (string), `relationship_type` (string), `data_source?` (string), `name_variation_handling?` (boolean), `date_filter?` (object), `location_filter?` (string), `output_format?` (string)

### `extract_last_name`

A tool designed to extract the last name from a full name string. It is capable of handling names with multiple parts, various delimiters, and additional name components such as prefixes and suffixes.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `include_prefixes?` (boolean), `include_suffixes?` (boolean), `output_format?` (string), `handle_nicknames?` (boolean)

### `film_director_lookup`

An advanced tool designed to find the director of a given film by searching through a comprehensive film database. It supports various input formats, handles special characters in film titles, and offers enhanced search capabilities with additional filters.

`film_title` (string), `language?` (string), `case_sensitive?` (boolean), `exact_match?` (boolean), `release_year?` (integer), `genre?` (string), `director_nationality?` (string), `fuzzy_match?` (boolean), `database?` (string)

### `longest_alphabetical_substring`

A tool designed to find the longest substring of consecutive letters in alphabetical order within a given string. It efficiently processes the input to identify and return the longest sequence. The tool now includes options for case sensitivity, minimum substring length, and handling of non-letter characters.

`input_string` (string), `case_sensitive?` (boolean), `min_length?` (integer), `include_non_letters?` (boolean)

### `string_length_calculator`

An advanced tool for calculating the length of strings with enhanced options for ignoring specific characters, substrings, or positions. It supports various output formats and includes options for case sensitivity and range-based position ignoring.

`input` (string), `ignore_characters?` (array), `ignore_substrings?` (array), `ignore_position?` (array), `ignore_position_range?` (object), `case_sensitive?` (boolean), `output_format?` (string)

## task-024

[Вопрос 24](questions.md#task-024)

### `author_lookup`

An advanced tool for identifying the author of one or more literary works. It offers comprehensive search capabilities, including language and genre filters, and handles variations in input to ensure accurate author identification.

`titles` (array), `case_sensitive?` (boolean), `fuzzy_search?` (boolean), `output_format?` (string), `language?` (string), `publication_year?` (integer), `genre?` (string)

### `birth_year_lookup`

An advanced tool designed to retrieve the birth year of individuals based on their name, with enhanced disambiguation and data source handling capabilities. It supports querying structured biographical data sources and includes multiple options for disambiguation and output customization.

`name` (string), `data_source` (string), `disambiguation?` (object), `output_format?` (string), `cache_results?` (boolean)

### `next_year_calculator`

An advanced tool for calculating the year following a given year. It supports a wide range of year inputs, including negative and large numbers, and offers flexible output options. The tool now includes support for different calendar systems and additional output customization.

`year` (integer), `output_format?` (string), `calendar_system?` (string), `include_leap_year_info?` (boolean)

## task-025

[Вопрос 25](questions.md#task-025)

### `biographical_data_retriever`

An advanced tool for retrieving detailed biographical information about notable figures, including birth dates, from a comprehensive database or API. It supports multiple data types and languages, with enhanced source and accuracy specifications.

`name` (string), `data_type?` (string), `source?` (object), `language?` (array), `accuracy_level?` (string)

### `closest_palindrome_finder`

A sophisticated tool designed to find the closest palindrome number to a given year. It calculates potential palindrome numbers and determines the closest one, considering both past and future years. Users can specify search direction, output format, and range limits, and can also opt to find multiple equidistant palindromes.

`year` (integer), `direction?` (string), `output_format?` (string), `range_limit?` (integer), `return_multiple?` (boolean)

### `legal_case_info_extractor`

An advanced tool designed to extract comprehensive information about legal cases, focusing on identifying parties involved, case details, outcomes, and specific legal issues. It supports sophisticated search and filtering options to accommodate a wide range of legal queries, including jurisdiction and case type.

`case_name` (string), `year?` (integer), `party_type?` (string), `jurisdiction?` (string), `case_type?` (string), `legal_issues?` (array), `output_format?` (string)

## task-026

[Вопрос 26](questions.md#task-026)

### `advanced_sum_calculator`

An enhanced tool for calculating the sum of a list of numbers with advanced features. It supports various input types, provides options for output customization, and includes additional functionalities like statistical summaries and efficient handling of large datasets.

`numbers` (array), `output_format?` (string), `precision?` (integer), `statistics?` (boolean), `batch_processing?` (boolean)

### `historical_fact_retriever`

An advanced tool designed to retrieve detailed factual information about historical events or entities. It accesses a comprehensive database to provide accurate, concise, and customizable answers, supporting multiple languages and date formats.

`query` (string), `language?` (string), `date_format?` (string), `time_period?` (object), `depth?` (string), `source_reliability?` (string)

### `prime_factorization`

An enhanced tool designed to compute the prime factors of a given integer. It offers advanced options for handling special cases, customizing the output format, and providing detailed factorization information.

`number` (integer), `include_negative?` (boolean), `output_format?` (string), `handle_special_cases?` (boolean), `max_factor_limit?` (integer)

### `publication_info_retriever`

An advanced tool designed to retrieve comprehensive information about publications, including detailed metadata such as publishers, publication dates, editors, ISSN, and more. It also supports historical data retrieval and advanced querying capabilities.

`publication_name` (string), `info_type` (array), `historical_data?` (object), `query_filters?` (object)

## task-027

[Вопрос 27](questions.md#task-027)

### `char_to_binary`

An advanced tool for converting characters or strings into their binary representation. It supports various character encodings and offers multiple output customization options, including different binary formats and delimiters.

`input` (string), `output_format?` (string), `encoding?` (string), `delimiter?` (string), `pad_length?` (integer)

### `extract_first_name`

A versatile tool designed to extract the first name from a full name string. It accommodates various naming conventions, including middle names, suffixes, and prefixes, and provides flexibility in parsing names across different cultures. The tool handles edge cases and offers options for case sensitivity and delimiter customization.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `include_middle_name?` (boolean), `handle_suffixes?` (boolean), `handle_prefixes?` (boolean), `cultural_convention?` (string)

### `genealogy_query`

An enhanced tool for querying genealogical data to determine familial relationships of historical figures. It supports advanced search options, output customization, and additional filtering capabilities.

`individual_name` (string), `relationship_type?` (string), `include_titles?` (boolean), `output_format?` (string), `time_period?` (string), `geographical_location?` (string)

### `get_last_letter`

An enhanced tool designed to extract the last letter of a given string. It now includes advanced options for output customization, such as returning the letter's position in the alphabet and handling special cases like empty strings or strings with non-alphabetic characters.

`name` (string), `output_format?` (string), `ignore_non_alphabetic?` (boolean), `case_sensitive?` (boolean)

### `historical_family_tree_lookup`

An advanced tool designed to retrieve detailed familial relationships and historical context for historical figures. It queries genealogical databases to provide comprehensive information about family members, including parents, siblings, children, and extended relations, along with contextual historical data.

`name` (string), `birth_year?` (integer), `death_year?` (integer), `relationship` (string), `contextual_info?` (boolean), `location?` (string), `time_period?` (string)

## task-028

[Вопрос 28](questions.md#task-028)

### `enhanced_previous_year_calculator`

An advanced tool designed to calculate the year preceding a given year. It supports various input formats, provides options for output customization, and includes additional features such as error handling and support for different calendar systems.

`year` (integer), `output_format?` (string), `calendar_system?` (string), `error_handling?` (string)

### `historical_sports_data_query`

An enhanced tool designed to query detailed historical data about sports leagues, focusing on division names, their changes over time, and additional historical context. It provides functionalities to retrieve the year of name adoption, reasons for name changes, teams involved, and other related historical information.

`league` (string), `division_name` (string), `query_type` (string), `date_range?` (object), `event_filter?` (string)

### `nfl_standings_query`

A comprehensive tool for querying NFL team standings by year, team name, and additional filters, providing division placement, conference details, playoff qualification status, and more.

`team_name` (string), `year` (integer), `year_range?` (array), `conference?` (string), `playoff_status?` (boolean), `output_format?` (string)

## task-029

[Вопрос 29](questions.md#task-029)

### `advanced_first_letter_extractor`

An enhanced tool designed to extract the first letter of given strings with advanced customization options. It supports batch processing, multilingual input, case sensitivity settings, and offers various output formats and error handling mechanisms.

`input` (array), `ignore_non_alpha?` (boolean), `output_format?` (string), `case_sensitive?` (boolean), `language_support?` (array), `error_handling?` (string)

### `enhanced_family_relationship_finder`

An advanced tool designed to retrieve and analyze familial relationships of notable individuals, providing comprehensive information such as parents, siblings, children, spouses, and extended family members, with options for historical context and public prominence.

`individual_name` (string), `relationship_type` (string), `data_source?` (string), `time_period?` (string), `prominence_filter?` (string)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports various naming conventions, handles special characters, and provides enhanced options for international names and multi-part last names.

`full_name` (string), `delimiter?` (string), `handle_hyphenated?` (boolean), `case_sensitive?` (boolean), `multi_part_last_name?` (boolean), `international_support?` (boolean), `output_format?` (string)

### `film_info_retriever`

An enhanced tool for retrieving comprehensive information about films, including directors, cast, release dates, genres, box office earnings, awards, and reviews. It supports advanced search functionalities with complex query capabilities and can handle variations in film titles.

`film_title` (string), `info_type` (string), `year?` (integer), `language?` (string), `genre_filter?` (array), `actor_filter?` (array), `country?` (string), `release_year_range?` (object)

## task-030

[Вопрос 30](questions.md#task-030)

### `advanced_difference_calculator`

An enhanced tool designed to calculate the difference between two numbers, with additional options for output customization, error handling, and extended functionality to perform various mathematical operations.

`number1` (number), `number2` (number), `operation?` (string), `output_format?` (string), `handle_non_numeric?` (boolean)

### `character_counter`

An advanced tool for counting the number of characters in a given string. It offers options to ignore specific characters or positions, control case sensitivity, specify a range of positions to ignore, and customize the output format.

`input` (string), `ignore_characters?` (array), `ignore_position?` (array), `ignore_position_range?` (object), `case_sensitive?` (boolean), `output_format?` (string)

### `count_letters`

An advanced tool for counting the number of letters in given names or strings. It includes options for ignoring specific characters, positions, and case sensitivity, making it highly adaptable to various scenarios. Additionally, it offers multiple output formats for detailed analysis.

`input` (string), `ignore_characters?` (array), `ignore_position?` (array), `case_sensitive?` (boolean), `output_format?` (string)

### `extract_last_name`

A versatile tool designed to extract the last name from a full name string. It handles various name formats, including middle names and compound last names, and provides options for extensive customization.

`full_name` (string), `delimiter?` (string), `ignore_prefixes?` (array), `ignore_suffixes?` (array), `include_middle_names?` (boolean), `compound_last_name_delimiters?` (array)

### `extract_name_components`

A versatile tool designed to extract various components of a name from a full name string. It supports complex name formats, including prefixes, suffixes, and multiple delimiters, and provides options for detailed customization.

`full_name` (string), `delimiter?` (string), `output_format?` (string), `include_prefix?` (boolean), `include_suffix?` (boolean), `name_order?` (string)

### `family_relationship_finder`

An advanced tool designed to find and analyze familial relationships of individuals by querying a structured database of genealogical information. It supports a wide range of relationship types, accommodates various naming conventions, and considers historical and cultural contexts for more accurate results.

`individual_name` (string), `relationship_type` (string), `name_variants?` (boolean), `cultural_context?` (string), `historical_period?` (string), `include_extended_family?` (boolean)

### `movie_info_retriever`

An advanced tool for retrieving detailed information about movies, including the director, release year, cast, genre, box office earnings, awards, and user ratings. It is designed to handle complex queries for various movies and provide comprehensive details.

`movie_title` (string), `information_type` (array), `language?` (string), `year?` (integer), `source?` (string), `format?` (string)

## task-031

[Вопрос 31](questions.md#task-031)

### `character_to_binary`

An advanced tool for converting characters to their binary code representation. It supports a wide range of character inputs and offers multiple output formats, including options for encoding and padding.

`characters` (array), `output_format?` (string), `encoding?` (string), `padding?` (boolean)

### `extract_first_name`

A refined tool designed to extract the first name from a full name string. It handles various name formats, including international variations, and provides options for customization and enhanced accuracy.

`full_name` (string), `name_format?` (string), `ignore_prefixes?` (boolean), `ignore_suffixes?` (boolean), `case_sensitive?` (boolean), `handle_special_characters?` (boolean), `nickname_handling?` (boolean)

### `get_last_letter`

An enhanced tool designed to extract the last letter of a given string. It supports various character sets and offers multiple output options, including the last letter's position and handling multiple strings simultaneously. It also manages edge cases like empty strings and special characters.

`input` (string), `output_format?` (string), `handle_empty?` (boolean), `special_characters?` (boolean)

### `historical_genealogy_lookup`

An advanced tool designed to retrieve detailed genealogical information about historical figures, focusing on a wide range of family relationships and additional contextual data.

`figure_name` (string), `relationship_type` (string), `data_source?` (string), `output_format?` (string), `time_period?` (string), `geographical_region?` (string)

### `historical_genealogy_query`

An advanced tool designed to query genealogical information about historical figures, focusing on detailed familial relationships and historical contexts. It accesses a comprehensive database of historical records, offering enhanced search capabilities and output options.

`figure_name` (string), `relationship_type` (string), `historical_period?` (object), `output_format?` (string), `record_source?` (string)

## task-032

[Вопрос 32](questions.md#task-032)

### `character_counter`

An advanced tool for counting the occurrences of specified characters in one or more strings. It includes options for case sensitivity, output customization, and additional features such as counting multiple characters, ignoring whitespace, and providing detailed statistics.

`input` (array), `characters` (array), `case_sensitive?` (boolean), `ignore_whitespace?` (boolean), `output_format?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It handles various name formats, including international variations, and provides extensive customization options.

`full_name` (string), `ignore_prefixes?` (boolean), `ignore_suffixes?` (boolean), `output_format?` (string), `handle_middle_names?` (boolean), `international_format?` (boolean)

### `game_identifier`

An advanced tool for identifying video games based on a comprehensive set of criteria including release year, genre, developer, platform, publisher, and multiplayer support. It supports flexible querying and can handle partial matches, allowing for precise and versatile game identification.

`year` (integer), `genre` (string), `developer` (string), `platform?` (string), `publisher?` (string), `multiplayer?` (boolean), `partial_match?` (boolean)

### `game_info_retriever`

An advanced tool designed to retrieve comprehensive information about video games, including developers, publishers, release dates, genres, platforms, and ratings. It supports detailed queries about specific versions, remakes, and regional releases of games.

`game_title` (string), `release_year` (integer), `info_type` (array), `region?` (string), `language?` (string)

## task-033

[Вопрос 33](questions.md#task-033)

### `extract_first_name`

An advanced tool for extracting the first name from a full name string. It supports various name formats, including those with middle names and prefixes, and provides options for handling special cases. The tool also offers enhanced output format options for detailed name extraction information.

`full_name` (string), `delimiter?` (string), `output_format?` (string), `include_middle_name?` (boolean), `handle_prefixes?` (boolean)

### `film_info_retriever`

An advanced tool designed to retrieve comprehensive information about films, including directors, release dates, cast, genres, runtime, country of origin, and awards. It supports complex queries for various film-related data points and handles edge cases such as missing or ambiguous film titles. The tool now includes a 'detailed' mode for retrieving all available information about a film.

`film_title` (string), `information_type?` (array), `year?` (integer), `language?` (string), `detailed?` (boolean)

### `relationship_finder`

An advanced tool for discovering personal relationships of individuals, such as spouses, parents, children, and more, by querying a comprehensive database of biographical information. It supports complex queries and multiple data sources.

`person_name` (string), `relationship_types` (array), `data_sources?` (array), `output_format?` (string), `date_range?` (object), `location_filter?` (string)

### `reverse_string`

An advanced tool for reversing the order of characters in strings. It supports multiple input strings, offers output customization options, and includes additional features for selective reversal and whitespace handling.

`input` (array), `output_case?` (string), `reverse_mode?` (string), `whitespace_handling?` (string), `encoding?` (string)

## task-034

[Вопрос 34](questions.md#task-034)

### `consonant_counter`

An advanced tool designed to count the number of consonants in a given string. It offers customizable options such as ignoring specific characters or positions, case sensitivity, and provides multiple output formats including detailed reports.

`input` (string), `ignore_characters?` (array), `ignore_position?` (array), `case_sensitive?` (boolean), `output_format?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It handles various name formats, including those with prefixes, suffixes, and middle names. The tool offers enhanced output customization and options for case sensitivity and locale-specific parsing.

`full_name` (string), `output_format?` (string), `case_sensitive?` (boolean), `locale?` (string), `include_middle_name?` (boolean), `handle_prefix_suffix?` (boolean)

### `genealogy_query_tool`

An advanced tool designed to query genealogical databases to find detailed familial relationships and historical context of individuals, including historical figures.

`name` (string), `title?` (string), `relationship` (string), `date_range?` (object), `location?` (string), `source_preference?` (string)

### `historical_family_retriever`

An advanced tool designed to retrieve detailed familial relationships and comprehensive historical data for historical figures. It accesses multiple genealogical databases to provide accurate and context-rich information on family connections, with options for specifying time periods and data reliability.

`name` (string), `relationship?` (string), `include_titles?` (boolean), `historical_context?` (boolean), `time_period?` (string), `data_source?` (string), `reliability_level?` (integer)

## task-035

[Вопрос 35](questions.md#task-035)

### `date_digit_sum`

An advanced tool for calculating the sum of all digits in the day, month, and year of a given date. It supports various date formats, multiple calendar systems, and provides error handling for invalid inputs. Additionally, it can return the digit sum for each date component separately.

`date_input` (string), `date_format?` (string), `delimiter?` (string), `calendar_system?` (string), `output_mode?` (string)

### `genealogy_query`

An advanced tool designed to query genealogical databases to find familial relationships, including parents, siblings, and children of historical figures, with enhanced data source options and output formats.

`individual_name` (string), `relationship_type` (string), `data_source` (object), `name_variants?` (array), `output_format?` (string), `include_dates?` (boolean)

### `historical_biography_retriever`

An advanced tool designed to retrieve comprehensive biographical data, including dates of birth and death, places of birth and death, and notable works for historical figures. It accesses a vast historical database, handles various name formats and potential ambiguities, and provides results in multiple languages.

`name` (string), `data_type?` (string), `exact_match?` (boolean), `language?` (string), `time_period?` (string), `source_reliability?` (string)

## task-036

[Вопрос 36](questions.md#task-036)

### `ascii_converter`

A versatile tool for converting characters to their ASCII codes. It supports batch processing, customizable output formats, and various character encodings. The tool can handle a wide range of input sizes and provides options for error handling and output customization.

`characters` (array), `output_format?` (string), `encoding?` (string), `delimiter?` (string), `error_handling?` (string)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports a wide range of name formats, including international variations, and offers extensive customization options.

`full_name` (string), `name_format?` (string), `ignore_suffix?` (boolean), `output_format?` (string), `recognize_compound_last_names?` (boolean), `language_context?` (string)

### `film_info_retriever`

An advanced tool for retrieving detailed information about films, including directors, release dates, cast, genre, box office earnings, ratings, and runtime. It is designed to handle complex queries for various films and accommodate edge cases, providing a comprehensive overview of film details.

`film_title` (string), `information_type?` (string), `exact_match?` (boolean), `language?` (string), `year_of_release?` (integer)

### `get_last_character`

An enhanced tool for retrieving the last character of a given string. It handles various string inputs, provides multiple output customization options, and offers additional character information.

`input` (string), `output_format?` (string), `handle_empty?` (boolean)

### `relationship_query`

An advanced tool for querying personal relationships, capable of identifying various types of relationships such as spouses, partners, parents, children, and siblings. It is designed to handle complex queries with temporal and status-based filtering, providing accurate and comprehensive relationship information.

`individual_name` (string), `relationship_type?` (string), `historical_context?` (boolean), `multiple_results?` (boolean), `relationship_status?` (string), `time_period?` (object)

## task-037

[Вопрос 37](questions.md#task-037)

### `distinct_combinations`

An advanced tool for generating and counting distinct combinations of letters from a given string. It offers options for case sensitivity, order specification, filtering specific characters, specifying combination length, and excluding certain combinations.

`input` (string), `case_sensitive?` (boolean), `ordered?` (boolean), `output_format?` (string), `filter_characters?` (string), `combination_length?` (array), `exclude_combinations?` (array)

### `extract_first_name`

An advanced tool for extracting the first name from a full name string. It supports various name formats, delimiters, and provides robust handling of edge cases, including international names and special characters. The tool can also handle middle names and suffixes, offering flexible extraction options.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `include_middle_name?` (boolean), `handle_suffix?` (boolean), `name_format?` (string)

### `family_relationship_query`

An advanced tool designed to retrieve detailed family relationship information, focusing on identifying the children of a given individual. It supports complex queries with options for filtering by relationship type, age range, gender, and more, along with customizable output formats.

`individual_name` (string), `relationship_type?` (string), `age_range?` (object), `gender?` (string), `output_format?` (string)

### `resolution_sponsor_finder`

An advanced tool designed to identify co-sponsors of legislative resolutions. It searches through legislative records to find individuals who sponsored specific resolutions alongside a known sponsor, with enhanced filtering options for more precise results.

`resolution_topic` (string), `known_sponsor` (string), `year_range?` (array), `output_format?` (string), `legislative_body?` (string), `political_party?` (string), `geographic_region?` (string), `resolution_type?` (string)

## task-038

[Вопрос 38](questions.md#task-038)

### `adaptation_finder`

A comprehensive tool designed to identify plays adapted into films and associated with specific musical compositions. It offers advanced filtering options by adaptation type, musical arrangement, year of adaptation, director, and composer.

`play_title?` (string), `film_adaptation` (boolean), `musical_arrangement` (string), `output_format?` (string), `year_of_adaptation?` (integer), `director?` (string), `composer?` (string)

### `author_lookup`

An advanced tool for identifying the author(s) of a given literary work. It searches through an enriched database of books and authors, providing accurate results even for works with multiple authors, pseudonyms, or similar titles. The tool supports complex queries and offers detailed output options.

`title` (string), `output_format?` (string)

### `enhanced_unique_character_counter`

An advanced tool designed to count the number of unique characters in a given string or set of strings. It supports various input scenarios, including mixed case, non-alphabetic characters, and multiple languages.

`input_strings` (array), `case_sensitive?` (boolean), `include_non_alphabetic?` (boolean), `character_set?` (string), `detailed_output?` (boolean)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It can handle names with middle names, initials, prefixes, suffixes, and special characters, and supports various cultural naming conventions.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `include_prefixes?` (boolean), `include_suffixes?` (boolean), `cultural_convention?` (string)

## task-039

[Вопрос 39](questions.md#task-039)

### `author_lookup`

An advanced tool for identifying the author(s) of a given literary work. It supports querying by title, ISBN, and can handle variations in title names. It also provides options for detailed author information.

`title` (string), `title_variations?` (array), `isbn?` (string), `include_coauthors?` (boolean), `output_format?` (string), `language?` (string)

### `education_lookup`

An advanced tool for retrieving detailed educational background information of historical and contemporary figures. It queries a comprehensive database of biographical data to provide nuanced details about the institutions attended, degrees obtained, and other relevant educational experiences of the specified individual.

`name` (string), `time_period?` (string), `output_format?` (string), `degree_type?` (string), `institution_type?` (string), `location?` (string)

### `substring_extractor`

An advanced tool for extracting a specified number of characters from a string. It supports extraction from the start, end, or a specified position within the string, with options for handling short or empty strings and customizing the output format.

`input` (string), `length` (integer), `position` (string), `start_index?` (integer), `output_format?` (string), `handle_short_strings?` (boolean)

## task-040

[Вопрос 40](questions.md#task-040)

### `ascii_lookup`

An enhanced tool for retrieving ASCII codes of characters, supporting extended batch processing, additional output formats, and customizable processing options.

`characters` (array), `output_format?` (string), `case_sensitive?` (boolean), `include_non_printable?` (boolean)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It handles various name formats, including those with prefixes, suffixes, and middle names. The tool offers enhanced output customization options and supports locale-specific name parsing.

`full_name` (string), `output_format?` (string), `case_sensitive?` (boolean), `locale?` (string), `include_middle_name?` (boolean)

### `extract_last_character`

A versatile tool designed to extract the last character from a given string. It includes options for handling empty strings, trimming whitespace, and specifying various output formats.

`input` (string), `handle_empty?` (boolean), `output_format?` (string), `trim_whitespace?` (boolean), `error_message?` (string)

### `genealogy_lookup`

An advanced tool designed to retrieve detailed genealogical information about historical figures, focusing on a wide range of familial relationships and providing comprehensive historical context.

`figure_name` (string), `relationship_type` (string), `historical_context?` (object), `time_period?` (string), `multiple_figures?` (array)

### `historical_family_retriever`

An advanced tool designed to retrieve and analyze familial relationships of historical figures from multiple genealogical databases. It offers sophisticated search capabilities to manage complex names, titles, and additional search parameters for enhanced precision.

`name` (string), `relationship` (string), `database_source?` (array), `name_format?` (string), `date_range?` (object), `geographical_filter?` (string)

## task-041

[Вопрос 41](questions.md#task-041)

### `char_to_binary`

An advanced tool for converting characters into their binary code representations. It supports multiple input characters, customizable output formats, and various character encodings.

`characters` (array), `output_format?` (string), `error_handling?` (string), `encoding?` (string), `delimiter?` (string), `replacement_character?` (string)

### `enhanced_family_relationship_finder`

An advanced tool designed to retrieve and analyze familial relationships for one or more individuals. It supports a wide range of relationship types, handles variations in name spellings, and provides detailed contextual information. The tool can process complex family structures and offers customizable output formats.

`individual_names` (array), `relationship_types?` (array), `name_variations?` (boolean), `contextual_information?` (boolean), `relationship_depth?` (integer), `output_format?` (string)

### `extract_first_name`

A refined tool designed to extract the first name from a full name string. It accounts for different name structures and formats, providing flexibility in handling various cultural naming conventions. The tool now includes options for handling middle names, suffixes, prefixes, initials, and nicknames, and allows specification of delimiters used in the name string.

`full_name` (string), `name_format?` (string), `case_sensitive?` (boolean), `delimiter?` (string), `handle_initials?` (boolean), `nickname_handling?` (string)

### `film_info_retriever`

An advanced tool for retrieving comprehensive information about films, including directors, release dates, cast, genre, box office performance, awards, and user ratings. It is designed to handle various queries related to film information with enhanced search capabilities.

`film_title` (string), `information_type?` (string), `exact_match?` (boolean), `language?` (string), `year?` (integer), `genre_filter?` (string), `fuzzy_search?` (boolean)

### `last_letter_extractor_v2`

An enhanced tool designed to extract the last letter of a given string or multiple strings. It supports various input scenarios, including different character sets, case sensitivity options, and potential edge cases.

`input` (string), `ignore_non_alphabetic?` (boolean), `case_sensitive?` (boolean), `character_set?` (string), `multiple_inputs?` (array)

## task-042

[Вопрос 42](questions.md#task-042)

### `digit_sum_calculator`

An advanced tool designed to calculate the sum of the digits of a given number. It supports various numerical inputs, including negative numbers and numbers in different bases, and provides the sum of their digits in multiple formats.

`number` (integer), `base?` (integer), `output_format?` (string)

### `organization_founding_date_retriever`

An advanced tool designed to retrieve detailed founding information of organizations. It accesses multiple historical databases, APIs, and web archives to provide comprehensive and accurate information.

`organization_name` (string), `data_source?` (string), `output_format?` (string), `include_founder_names?` (boolean), `include_founding_location?` (boolean)

### `publication_publisher_finder`

An advanced tool designed to identify the publisher of a given publication. It searches through a specified database of publications and returns the publisher's name, with options for filtering by publication date, language, and publisher location.

`publication_name` (string), `database` (string), `case_sensitive?` (boolean), `exact_match?` (boolean), `publication_date?` (string), `language?` (string), `publisher_location?` (string)

## task-043

[Вопрос 43](questions.md#task-043)

### `char_to_binary`

An advanced tool for converting characters or strings into their binary code representation. It supports various output formats, handles edge cases like non-alphabetic characters, and offers enhanced customization options for encoding and output formatting.

`input` (string), `output_format?` (string), `include_prefix?` (boolean), `encoding?` (string), `delimiter?` (string), `bit_length?` (integer)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports a wide range of naming conventions and formats, offering enhanced flexibility for different cultural contexts and complex naming structures.

`full_name` (string), `name_format?` (string), `custom_delimiter?` (string), `include_middle_names?` (boolean), `handle_suffixes?` (boolean), `handle_prefixes?` (boolean), `special_character_handling?` (string)

### `first_letter_extractor`

An advanced tool designed to extract the first letter from a given string. It handles various input types, including strings with leading whitespace and non-alphabetic characters, and provides extensive options for output customization and error handling.

`input` (string), `case_sensitive?` (boolean), `output_format?` (string), `ignore_whitespace?` (boolean), `handle_non_alpha?` (string)

### `historical_genealogy_lookup`

An advanced tool designed to retrieve comprehensive genealogical information about historical figures, focusing on a wide range of familial relationships and providing detailed historical context. It is equipped to handle variations in name spellings and provide contextually accurate results across different time periods.

`figure_name` (string), `relationship_type?` (string), `historical_context?` (boolean), `time_period?` (string), `data_sources?` (array)

### `historical_relationship_finder`

An advanced tool designed to find and analyze familial relationships of historical figures. It queries a comprehensive database to retrieve detailed information about parents, siblings, spouses, children, and extended relatives, accommodating variations in name spellings, titles, and historical contexts. The tool also provides options for handling ambiguous data and incomplete records.

`figure_name` (string), `relationship_type` (string), `name_variations?` (boolean), `historical_context?` (string), `ambiguity_resolution?` (string), `data_source_priority?` (array)

## task-044

[Вопрос 44](questions.md#task-044)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It handles various name formats, including international and hyphenated names, and provides extensive customization options.

`full_name` (string), `ignore_prefixes?` (boolean), `ignore_suffixes?` (boolean), `case_sensitive?` (boolean), `handle_middle_names?` (boolean), `handle_hyphenated_names?` (boolean), `international_format?` (boolean), `delimiter?` (string), `special_character_handling?` (string)

### `first_letter_extractor_v2`

An advanced tool designed to extract the first letter from one or more given strings, accommodating various input formats, ensuring robust handling of edge cases, and offering enhanced customization options.

`inputs` (array), `ignore_non_letters?` (boolean), `case_sensitive?` (boolean), `character_set?` (string), `output_format?` (string)

### `historical_genealogy_lookup`

An advanced tool designed to retrieve comprehensive genealogical information about historical figures, including parentage, familial relationships, birth and death dates, notable achievements, and historical context.

`individual_name` (string), `name_variations?` (boolean), `output_format?` (string), `include_dates?` (boolean), `include_achievements?` (boolean), `historical_period?` (string), `relationship_filter?` (array)

### `historical_relationship_finder`

An advanced tool designed to find and analyze familial relationships of historical figures by querying a wide range of historical databases, texts, and genealogical records. It is capable of handling ambiguous and incomplete data, providing the most likely relationships based on a comprehensive analysis of available information.

`figure_name` (string), `relationship_type` (string), `data_source?` (array), `confidence_threshold?` (number), `date_range?` (object), `additional_filters?` (object)

## task-045

[Вопрос 45](questions.md#task-045)

### `enhanced_family_relationship_query`

An advanced tool designed to retrieve comprehensive family relationship information. It focuses on identifying the children of a given individual and supports querying a wide range of familial connections. The tool can handle multiple results and provides options for detailed filtering and information retrieval.

`individual_name` (string), `relationship_type?` (string), `include_details?` (boolean), `max_results?` (integer), `sort_order?` (string), `filter_by_age?` (object)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It handles various name formats, including those with prefixes, suffixes, and middle names. The tool offers enhanced output customization and supports locale-specific parsing.

`full_name` (string), `output_format?` (string), `include_middle_name?` (boolean), `case_sensitive?` (boolean), `locale?` (string)

### `legislative_sponsor_finder`

An advanced tool designed to find sponsors and co-sponsors of legislative resolutions. It offers comprehensive search capabilities to locate specific resolutions and their associated sponsors, with enhanced filtering and output options.

`resolution_title` (string), `sponsor_name?` (string), `year?` (integer), `output_format?` (string), `sponsor_party?` (string), `resolution_status?` (string)

## task-046

[Вопрос 46](questions.md#task-046)

### `enhanced_combined_length_calculator`

An advanced tool designed to calculate the combined length of multiple strings with enhanced customization options, including case sensitivity, whitespace handling, and detailed output formatting.

`input` (array), `ignore_characters?` (array), `ignore_position?` (array), `case_sensitive?` (boolean), `trim_whitespace?` (boolean), `output_format?` (string)

### `extract_first_name`

An advanced tool for extracting the first name from a full name string. It supports multiple input names, handles various name formats including those with middle names, initials, and cultural variations. The tool can also extract nicknames and provides flexible output options.

`names` (array), `case_sensitive?` (boolean), `output_format?` (string), `nickname_extraction?` (boolean), `cultural_variation_handling?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports various naming conventions, including middle names, prefixes, and suffixes, and handles edge cases like single-word names. The tool also applies enhanced culture-specific rules for last name extraction.

`full_name` (string), `delimiter?` (string), `culture_specific?` (boolean), `include_middle_name?` (boolean), `handle_prefix_suffix?` (boolean), `culture_code?` (string)

### `historical_family_finder`

An advanced tool designed to find and analyze familial relationships of historical figures. It queries comprehensive databases to retrieve detailed information about parents, siblings, children, spouses, and extended family members, while considering historical context and name variants.

`figure_name` (string), `relationship_type` (string), `historical_context?` (string), `name_variants?` (boolean), `include_extended_family?` (boolean), `data_source_preference?` (string)

### `relationship_finder`

An advanced tool designed to find and retrieve relational data about individuals, focusing on familial connections such as parents, siblings, spouses, children, and extended family members. It supports complex queries involving multiple individuals and detailed historical or geographical context.

`individual_name` (string), `relationship_type` (string), `context?` (object), `output_format?` (string), `multiple_individuals?` (array)

## task-047

[Вопрос 47](questions.md#task-047)

### `book_info_retriever`

An advanced tool designed to retrieve comprehensive information about books, including the author, publication date, genre, ISBN, publisher, and reviews. It is capable of handling queries for various book titles and providing detailed information based on user preferences.

`title` (string), `author_only?` (boolean), `additional_info?` (boolean), `include_reviews?` (boolean), `publication_year_range?` (object), `genre_filter?` (string)

### `education_lookup`

An advanced tool designed to retrieve detailed educational background information for individuals. It searches through one or more datasets of biographical information to find the institutions attended by the specified person, with options to filter by institution type and time period.

`name` (string), `datasets` (array), `output_format?` (string), `include_multiple_entries?` (boolean), `institution_type?` (string), `time_period?` (object)

### `find_longest_word`

An advanced tool for identifying the longest word(s) in a given string. It offers enhanced options for handling punctuation, case sensitivity, custom delimiters, number inclusion, minimum word length, and tie handling. It can also return the position of the longest word(s) in the original string.

`input_string` (string), `ignore_punctuation?` (boolean), `case_sensitive?` (boolean), `custom_delimiters?` (array), `ignore_words?` (array), `include_numbers?` (boolean), `min_word_length?` (integer), `return_positions?` (boolean), `handle_ties?` (boolean)

## task-048

[Вопрос 48](questions.md#task-048)

### `character_counter`

An advanced tool for counting occurrences of specific characters in strings. It offers options for case sensitivity, ignoring specific characters or positions, counting within specified ranges, and distinguishing between alphabetic and non-alphabetic characters. It also provides flexible output formats, including detailed reports.

`input` (string), `characters` (array), `case_sensitive?` (boolean), `ignore_characters?` (array), `ignore_position?` (array), `count_range?` (object), `count_non_alphabetic?` (boolean), `output_format?` (string)

### `extract_first_name`

An advanced tool for extracting the first name from a full name string. It supports a wide range of name formats, cultural naming conventions, and additional name components such as middle names and titles.

`full_name` (string), `delimiter?` (string), `cultural_format?` (string), `include_middle_name?` (boolean), `title_handling?` (string)

### `family_relationship_finder`

An advanced tool designed to retrieve detailed familial relationships of individuals, focusing on identifying parents, siblings, children, grandparents, grandchildren, and cousins. It accesses a comprehensive database of biographical information and allows for customized data source selection.

`individual_name` (string), `relationship_type` (string), `data_source?` (string), `include_extended_family?` (boolean), `date_of_birth?` (string)

### `movie_info_retriever`

An advanced tool for retrieving comprehensive information about movies, including directors, release dates, cast members, genres, ratings, and box office performance. It is designed to handle various input formats, provide accurate results, and offer customizable search options.

`movie_title` (string), `information_type?` (string), `case_sensitive?` (boolean), `language?` (string), `data_source?` (string)

## task-049

[Вопрос 49](questions.md#task-049)

### `advanced_letter_counter`

An enhanced tool for counting occurrences of specified characters within strings. It supports multiple characters, offers options for case sensitivity, and can handle multiple strings. Additionally, it provides detailed output options such as frequency distribution and position indices.

`input` (array), `letters` (array), `case_sensitive?` (boolean), `output_format?` (string)

### `book_author_finder`

An advanced tool designed to find the author(s) of a given book title. It searches through a comprehensive bibliographic database and returns the author(s), with enhanced options for disambiguation and additional metadata.

`book_title` (string), `publication_year?` (integer), `publisher?` (string), `output_format?` (string), `language?` (string), `edition?` (string), `multiple_authors?` (boolean)

### `education_lookup`

An advanced tool designed to retrieve comprehensive educational background information for individuals, focusing on their place of study, level of education, and time period. It is capable of handling complex queries for various individuals and providing detailed educational details in multiple formats.

`name` (string), `data_source` (string), `output_format?` (string), `education_level?` (string), `time_period?` (string), `institution?` (string)

## task-050

[Вопрос 50](questions.md#task-050)

### `biographical_data_retriever`

An advanced tool for retrieving comprehensive biographical information about sports figures. It supports a wide range of queries, including personal details, career achievements, and more, with enhanced output options.

`figure_name` (string), `data_type` (string), `output_format?` (string), `language?` (string), `include_sources?` (boolean)

### `date_digit_sum`

An enhanced tool designed to calculate the sum of all digits in the day, month, and year of a given date. It supports a wide range of date formats, offers multiple digit summation methods, and provides flexible options for handling invalid inputs. Additionally, it can return detailed breakdowns of digit sums by date component.

`date` (string), `date_format?` (string), `handle_invalid?` (string), `summation_method?` (string), `return_breakdown?` (boolean)

### `family_relationship_finder`

An advanced tool for retrieving and analyzing familial relationships of individuals. It searches a database to find and return specified family members, such as parents, siblings, children, and extended family, with options for detailed analysis and filtering.

`individual_name` (string), `relationship_type` (string), `database_source?` (string), `output_format?` (string), `age_filter?` (object), `location_filter?` (string)

## task-051

[Вопрос 51](questions.md#task-051)

### `advanced_first_letter_extractor`

An enhanced tool designed to extract the first letter of a given string with advanced options for handling various string types, including multilingual support and special character management. It offers flexible configurations for whitespace handling and output formatting.

`input` (string), `ignore_whitespace?` (boolean), `case_sensitive?` (boolean), `multilingual_support?` (boolean), `special_character_handling?` (string), `output_format?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It handles names with multiple parts, ignores additional components beyond the first name, and offers enhanced options for handling prefixes, suffixes, middle names, and cultural naming conventions.

`full_name` (string), `ignore_prefixes?` (boolean), `ignore_suffixes?` (boolean), `handle_middle_names?` (boolean), `cultural_variations?` (string), `delimiter?` (string), `case_sensitive?` (boolean)

### `extract_last_letter`

A versatile tool designed to extract the last letter or a specified number of characters from a given string. It is capable of handling various input scenarios, including special characters and different case sensitivities, and provides options for future enhancements.

`input` (string), `ignore_whitespace?` (boolean), `case_sensitive?` (boolean), `num_characters?` (integer), `include_special_characters?` (boolean), `validation?` (string)

### `extract_last_name`

An advanced tool for extracting the last name from a full name string. It supports various name formats, handles titles, suffixes, and multi-part last names, and provides extensive customization options.

`full_name` (string), `name_format?` (string), `delimiter?` (string), `ignore_case?` (boolean), `title_handling?` (boolean), `suffix_handling?` (boolean), `multi_part_last_name?` (boolean)

### `film_cast_search`

An advanced tool for searching film cast information, enabling users to identify actors or actresses who played specific characters in films, with enhanced search capabilities for more precise results.

`film_title` (string), `character_name` (string), `year?` (integer), `version?` (string), `genre?` (string), `director?` (string), `country_of_origin?` (string)

### `relationship_finder`

An advanced tool designed to find and analyze familial relationships, such as siblings, parents, children, and spouses, between individuals based on comprehensive biographical data. It supports complex queries and customizable outputs.

`person_name` (string), `relationship_type` (string), `data_source` (string), `output_format?` (string), `age_filter?` (object), `location_filter?` (string)

### `string_concatenator`

An advanced tool for concatenating strings with enhanced customization options. It allows for the combination of multiple strings or characters into a single output, with features for trimming, case transformation, and prefix/suffix addition.

`strings` (array), `separator?` (string), `output_format?` (string), `trim_whitespace?` (boolean), `case_transformation?` (string), `prefix?` (string), `suffix?` (string)

## task-052

[Вопрос 52](questions.md#task-052)

### `extract_last_name`

A refined tool designed to extract the last name from a full name string. It handles various name formats, special characters, and cultural naming conventions. It also supports middle names, initials, and suffixes.

`full_name` (string), `delimiter?` (string), `ignore_case?` (boolean), `trim_spaces?` (boolean), `include_middle_names?` (boolean), `cultural_format?` (string), `suffix_handling?` (boolean), `standardize_format?` (boolean), `last_name_position?` (integer)

### `first_letter_extractor_v2`

An advanced tool designed to extract the first letter from a given string or list of strings. It handles various input formats, provides options for output customization, and includes advanced features for enhanced functionality.

`input` (array), `ignore_leading_spaces?` (boolean), `output_format?` (string), `case_sensitive?` (boolean), `handle_special_characters?` (boolean)

### `genealogy_lookup`

An advanced tool for retrieving detailed genealogical information about historical figures, focusing on a wide range of familial relationships, with options for specifying time period and location.

`individual_name` (string), `relationship_type?` (string), `name_variations?` (boolean), `data_source?` (string), `time_period?` (string), `location?` (string), `output_format?` (string)

### `genealogy_query`

An advanced tool designed to retrieve comprehensive genealogical information about historical figures, focusing on a wide range of family relationships and offering enhanced data handling capabilities.

`figure_name` (string), `relationship_type` (string), `data_source` (object), `handle_discrepancies?` (object), `date_range?` (object)

## task-053

[Вопрос 53](questions.md#task-053)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports a wide range of international naming conventions, handles middle names, prefixes, and suffixes, and offers flexible output formats.

`full_name` (string), `ignore_suffix?` (boolean), `ignore_prefix?` (boolean), `output_format?` (string), `handle_middle_names?` (boolean), `locale?` (string)

### `film_identifier`

A comprehensive tool designed to identify films based on a wide range of criteria including release year, genre, language, country of origin, runtime, and notable contributors. It supports advanced filtering to handle complex queries, allowing for detailed film searches.

`year` (integer), `genre?` (string), `language?` (string), `country?` (string), `runtime?` (integer), `contributors` (array)

### `film_info_retriever`

An enhanced tool designed to retrieve comprehensive information about films, including production details such as producers, directors, release dates, genres, ratings, and box office performance.

`film_titles` (array), `year?` (integer), `info_type` (array)

### `unique_letter_counter`

An advanced tool designed to count the number of unique letters in a given string, with options for case sensitivity, character filtering, and extended functionality for different alphabets and custom character sets.

`input` (string), `case_sensitive?` (boolean), `ignore_non_alpha?` (boolean), `alphabet?` (string), `custom_characters?` (string), `detailed_statistics?` (boolean)

## task-054

[Вопрос 54](questions.md#task-054)

### `advanced_consonant_counter`

An enhanced tool for counting consonants in a given string, supporting multiple alphabets and advanced customization options for character handling and output formatting.

`input` (string), `ignore_special_characters?` (boolean), `case_sensitive?` (boolean), `output_format?` (string), `alphabet?` (string), `include_numbers?` (boolean)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string, accommodating various name formats, cultural variations, and additional complexities such as middle names and suffixes.

`full_name` (string), `ignore_prefixes?` (boolean), `delimiter?` (string), `handle_middle_names?` (boolean), `ignore_suffixes?` (boolean), `case_sensitive?` (boolean), `special_character_handling?` (string)

### `genealogy_lookup`

An advanced tool for retrieving detailed genealogical information about historical figures. It handles variations in name formats and titles, providing familial relationships, geographical context, historical period, and additional context.

`name` (string), `relationship` (string), `include_dates?` (boolean), `database?` (string), `geographical_context?` (string), `historical_period?` (string), `include_context?` (boolean)

### `historical_family_relationships`

An advanced tool designed to retrieve detailed familial relationships of historical figures, allowing users to query for parents, siblings, spouses, children, and other relations with enhanced specificity and context.

`figure_name` (string), `relationship_type?` (array), `historical_context?` (string), `name_variations?` (boolean), `gender?` (string), `data_source?` (string)

## task-055

[Вопрос 55](questions.md#task-055)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It handles various naming conventions, edge cases, and complex naming structures including middle names, prefixes, and suffixes.

`full_name` (string), `delimiter?` (string), `cultural_convention?` (string), `include_middle_names?` (boolean), `handle_prefixes_suffixes?` (boolean)

### `genealogy_lookup`

An advanced tool for retrieving detailed genealogical information about historical figures. It provides insights into family relationships, such as parents, siblings, offspring, and extended family, while offering options to consider name variations, historical context, time periods, and geographical regions.

`person_name` (string), `relationship_type` (string), `name_variations?` (boolean), `historical_context?` (boolean), `time_period?` (string), `geographical_region?` (string), `data_source_reliability?` (string)

### `historical_relationship_finder`

An advanced tool designed to find and analyze familial relationships of historical figures by querying multiple genealogical databases. It supports a wide range of relationship types and can handle complex historical contexts, offering enhanced accuracy and reliability options.

`figure_name` (string), `relationship_type` (string), `historical_context?` (object), `data_sources?` (array), `data_accuracy?` (string)

### `reverse_string`

An advanced tool designed to reverse the order of characters in a given string. It supports various input types and provides enhanced options for handling special cases, including case sensitivity, formatting, and character exclusions.

`input` (string), `ignore_case?` (boolean), `preserve_formatting?` (boolean), `exclude_characters?` (array), `reverse_by_word?` (boolean)

## task-056

[Вопрос 56](questions.md#task-056)

### `char_to_binary`

An enhanced tool for converting characters or strings into their binary code representation. It supports a wider range of encodings, customizable output formats, and additional features for improved usability and flexibility.

`input` (string), `encoding?` (string), `output_format?` (string), `padding?` (boolean), `error_handling?` (string)

### `extract_name_components`

An advanced tool designed to extract name components such as first name, middle name, and last name from a full name string. It supports processing multiple names, handles various name formats, and offers enhanced customization options.

`names` (array), `ignore_prefixes?` (boolean), `ignore_suffixes?` (boolean), `extract_middle_name?` (boolean), `output_format?` (string), `name_order?` (string)

### `family_relationship_finder`

An advanced tool for discovering familial relationships and constructing family trees. It queries structured databases or APIs to retrieve comprehensive information about family members, supporting complex queries and detailed outputs.

`individual_names` (array), `relationship_types` (array), `data_source` (string), `output_format?` (string), `filters?` (object)

### `get_last_letter`

An advanced tool for retrieving the last letter of a given string. It is designed to handle various input scenarios, including different string lengths, character sets, and additional options for whitespace and special character handling.

`input` (string), `case_sensitive?` (boolean), `error_handling?` (string), `trim_whitespace?` (boolean), `character_set?` (string), `include_special_characters?` (boolean)

### `relationship_finder`

An advanced tool for discovering familial relationships of individuals, with enhanced querying capabilities and output options. It accesses comprehensive biographical databases to retrieve detailed information about family members.

`individual_name` (string), `relationship_type` (string), `data_source?` (string), `output_format?` (string), `time_period?` (string), `location?` (string)

## task-057

[Вопрос 57](questions.md#task-057)

### `ascii_converter`

An advanced tool for converting characters to their ASCII codes. It supports multiple characters, offers various output customization options, and includes additional features such as case conversion and non-ASCII character filtering.

`characters` (array), `output_format?` (string), `case_conversion?` (string), `filter_non_ascii?` (boolean)

### `extract_last_letter`

An enhanced tool designed to extract the last letter from a given string or set of strings. It includes options for handling multiple inputs, customizing the output format, and additional features for case sensitivity and error handling.

`input` (array), `output_format?` (string), `case_sensitive?` (boolean), `error_handling?` (string)

### `extract_name_component`

An advanced tool for extracting specific components from a full name string, such as first name, middle name, or last name. It is designed to handle various name formats, special characters, and cultural naming conventions.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `component?` (string), `handle_prefixes?` (boolean), `cultural_format?` (string)

### `movie_info_retriever`

An advanced tool for retrieving comprehensive information about movies, including directors, release years, cast members, genres, runtimes, and ratings. It is designed to handle complex queries for various movie attributes and provide accurate results.

`movie_title` (string), `attributes?` (array), `exact_match?` (boolean), `language?` (string), `release_date_range?` (object), `minimum_rating?` (number)

### `relationship_query`

An advanced tool designed to query and retrieve relationship information for individuals, focusing on identifying spouses and other relationship types. It supports flexible querying to accommodate variations in names, multiple relationships, and enhanced data source integration.

`individual_name` (string), `data_source` (string), `name_variations?` (boolean), `multiple_spouses?` (boolean), `relationship_type?` (string), `date_range?` (object), `confidence_level?` (number)

## task-058

[Вопрос 58](questions.md#task-058)

### `char_to_binary`

An advanced tool for converting characters or strings to their binary code representation. It supports a wide range of encoding schemes and offers extensive options for output customization, including error handling and batch processing.

`input` (string), `encoding?` (string), `output_format?` (string), `error_handling?` (string), `batch_processing?` (boolean)

### `extract_last_name`

A comprehensive tool designed to extract the last name from a given full name string. It supports a wide range of name formats, handles special cases such as hyphenated or compound last names, and provides options for cultural and locale-specific name conventions.

`full_name` (string), `name_format?` (string), `output_format?` (string), `locale?` (string), `handle_special_cases?` (boolean)

### `film_producer_identifier`

An advanced tool for identifying film producers who are also actors. It allows for comprehensive searches by film title, actor name, or production year, and provides detailed information about the producers, including their filmography and awards.

`film_title` (string), `actor_filter?` (boolean), `additional_info?` (boolean), `actor_name?` (string), `production_year?` (integer), `include_awards?` (boolean)

### `last_letter_extractor`

An advanced tool designed to extract the last meaningful character or sequence from a given string. It handles various input strings with enhanced options for output customization, including case sensitivity, multi-character suffixes, and additional output formats.

`input` (string), `ignore_special_characters?` (boolean), `case_sensitive?` (boolean), `multi_character_suffix?` (integer), `output_format?` (string)

### `movie_writer_lookup`

A comprehensive tool designed to find movies written by a specified writer. It supports multiple filtering options to refine search results, including genre, release year, language, and country of production.

`writer_name` (string), `genre_filter?` (string), `year_filter?` (integer), `year_range_filter?` (object), `language_filter?` (string), `country_filter?` (string), `case_sensitive?` (boolean)

## task-059

[Вопрос 59](questions.md#task-059)

### `char_to_binary`

An advanced tool for converting characters or strings into their binary code representation. It supports various input types, output formatting options, and additional features for encoding selection, error handling, and batch processing.

`input` (string), `output_format?` (string), `include_non_ascii?` (boolean), `encoding?` (string), `error_handling?` (string), `batch_processing?` (boolean)

### `character_extractor_v2`

An advanced tool designed to extract specific characters or sequences from strings based on their position, supporting multiple extraction modes and diverse output formats.

`input` (string), `position` (string), `custom_index?` (integer), `range_start?` (integer), `range_end?` (integer), `output_format?` (string), `multiple?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports a wide range of name formats, including international conventions, and offers options for handling middle names, initials, and hyphenated or compound last names.

`full_name` (string), `ignore_middle_names?` (boolean), `name_format?` (string), `handle_hyphenated_names?` (boolean), `language_context?` (string)

### `genealogy_lookup`

An enhanced tool designed to query genealogical databases to find familial relationships of historical figures. It provides advanced search capabilities to handle variations in historical records, with additional parameters for more precise queries.

`individual_name` (string), `title?` (string), `relationship` (string), `source_preference?` (array), `name_variations?` (boolean), `date_range?` (object), `geographical_filter?` (string)

### `genealogy_query`

An advanced tool designed to query genealogical databases to find detailed familial relationships of historical figures, with enhanced filtering and output options.

`name` (string), `relationship` (string), `data_sources?` (array), `output_format?` (string), `time_period?` (string), `location?` (string)

## task-060

[Вопрос 60](questions.md#task-060)

### `enhanced_year_calculator`

An advanced tool designed to calculate the year preceding a given year, with support for various calendar systems and enhanced output options. It handles a wide range of integer inputs, including negative years for BCE calculations, and provides the result in multiple formats, including historical context.

`year` (integer), `calendar_system?` (string), `output_format?` (string)

### `founding_date_retriever`

An advanced tool designed to retrieve the founding date of organizations, institutions, or events based on input queries. It parses the input to identify the entity and returns the relevant date with enhanced accuracy and flexibility.

`entity_name` (string), `source?` (string), `output_format?` (string), `confidence_level?` (string), `query_complexity?` (string)

### `journal_metadata_retriever`

An advanced tool for retrieving comprehensive metadata about journals, including publisher information, ISSN, impact factor, and indexing databases. It is designed to handle complex queries for various journals and provide accurate, up-to-date data with customizable output formats.

`journal_name` (string), `include_history?` (boolean), `output_format?` (string), `include_issn?` (boolean), `include_impact_factor?` (boolean), `include_indexing?` (boolean)

## task-061

[Вопрос 61](questions.md#task-061)

### `enhanced_film_director_lookup`

An advanced tool for retrieving the director(s) of a given film title. It supports partial matches, multiple directors, and offers enhanced search and filtering capabilities.

`film_title` (string), `exact_match?` (boolean), `handle_multiple_directors?` (boolean), `case_sensitive?` (boolean), `release_year?` (integer), `genre_filter?` (string), `language?` (string), `sort_by?` (string)

### `extract_last_name`

A versatile tool designed to extract the last name from a full name string. It accommodates names with special characters, varying structures, and international naming conventions, ensuring accurate extraction.

`full_name` (string), `delimiter?` (string), `handle_special_characters?` (boolean), `include_middle_names?` (boolean), `suffix_handling?` (boolean), `prefix_handling?` (boolean), `character_encoding?` (string)

### `spouse_identifier`

An advanced tool designed to identify the spouse(s) of a given individual by querying a relational database or dataset containing personal relationship information. It supports various name formats, database types, and provides options for handling complex relationship scenarios.

`person_name` (string), `name_format?` (string), `database` (string), `database_type?` (string), `multiple_spouses?` (boolean), `relationship_status?` (string), `case_sensitive?` (boolean)

## task-062

[Вопрос 62](questions.md#task-062)

### `biographical_relationship_finder`

An advanced tool designed to retrieve detailed biographical relationship information for a given individual, capable of identifying various personal connections such as spouse, parent, child, sibling, and more. It allows for filtering by date and location, and specifying the level of detail in the results.

`person_name` (string), `relationship_type?` (string), `include_multiple?` (boolean), `data_source?` (string), `date_filter?` (string), `location_filter?` (string), `detail_level?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports a wide range of name formats, including complex cultural naming conventions, and provides options for handling middle names, initials, and nicknames. The tool also allows customization of delimiters in custom name formats and can handle compound first names.

`full_name` (string), `name_format?` (string), `include_middle_initial?` (boolean), `include_nickname?` (boolean), `custom_delimiter?` (string), `handle_compound_first_names?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a given full name. It supports various naming conventions, including suffixes and prefixes, and handles edge cases such as single-word names, hyphenated names, and multiple delimiters.

`full_name` (string), `delimiter?` (string), `handle_hyphenated?` (boolean), `output_format?` (string), `case_sensitive?` (boolean), `include_suffix?` (boolean)

### `movie_director_lookup`

An advanced tool designed to find the director of a given movie title. It searches a movie database and returns the director's name, accommodating variations in title input. The tool now includes additional parameters for more precise searches and flexible output options.

`movie_title` (string), `fuzzy_search?` (boolean), `case_insensitive?` (boolean), `release_year?` (integer), `genre?` (string), `output_format?` (string), `max_results?` (integer)

### `sum_string_lengths_v2`

An enhanced tool designed to calculate the combined length of multiple strings with advanced input validation, output customization, and additional features like encoding support and detailed statistics.

`strings` (array), `output_format?` (string), `encoding?` (string), `include_whitespace?` (boolean)

## task-063

[Вопрос 63](questions.md#task-063)

### `biographical_info_retriever`

An advanced tool designed to retrieve comprehensive biographical and relational information about individuals, with enhanced focus on personal relationships and additional parameters for data customization.

`person_name` (string), `relationship_type` (string), `data_source?` (string), `name_variations?` (boolean), `timeframe?` (string), `data_format?` (string), `privacy_level?` (string)

### `count_repeated_letters`

An advanced tool designed to count the number of repeated letters in a given string. It offers options for case sensitivity, output customization, ignoring specific characters, and counting only consecutive repetitions.

`input` (string), `case_sensitive?` (boolean), `output_format?` (string), `ignore_characters?` (array), `consecutive_only?` (boolean)

### `extract_last_name`

A versatile tool designed to extract the last name from a full name string. It handles various name formats, including Western and Eastern styles, and can process middle names, suffixes, and prefixes. The tool also ignores leading or trailing spaces and offers case sensitivity options.

`full_name` (string), `ignore_case?` (boolean), `trim_spaces?` (boolean), `name_format?` (string), `include_middle_names?` (boolean), `handle_suffixes?` (boolean), `handle_prefixes?` (boolean)

### `film_director_lookup`

An advanced tool for retrieving the director of a specified film. It supports various input formats and provides options for handling multiple directors or similar film titles. The tool now includes additional parameters for more precise searches, such as release year and genre, and allows users to specify a preferred data source.

`film_title` (string), `language?` (string), `exact_match?` (boolean), `multiple_directors_handling?` (string), `release_year?` (integer), `genre?` (string), `data_source?` (string)

## task-064

[Вопрос 64](questions.md#task-064)

### `company_info_retriever`

An advanced tool designed to retrieve detailed historical and factual information about companies, including founding dates, founders, headquarters, industry, and more, from a comprehensive database.

`company_name` (string), `information_type?` (string), `case_sensitive?` (boolean), `include_variants?` (boolean), `year_range?` (array), `data_format?` (string), `include_subsidiaries?` (boolean)

### `enhanced_previous_year_calculator`

An advanced tool designed to calculate the year preceding a given year, with enhanced support for multiple calendar systems, complex date calculations, and diverse output formats.

`year` (integer), `calendar_system?` (string), `output_format?` (string), `include_leap_year_info?` (boolean), `adjust_for_era?` (boolean)

### `publication_info_retriever`

An advanced tool designed to retrieve comprehensive information about publications, including publisher, author, publication date, ISBN, language, and genre. It is capable of handling queries for various publications and can manage multiple editions or publishers. The tool also supports filtering by publication year range and author nationality.

`publication_title` (string), `info_type` (string), `edition?` (string), `output_format?` (string), `publication_year_range?` (array), `author_nationality?` (string)

## task-065

[Вопрос 65](questions.md#task-065)

### `distinct_combinations`

An advanced tool designed to calculate the number of distinct combinations of specified lengths from a given string. It efficiently handles strings of varying lengths, accounts for repeated characters, and offers additional customization options.

`input_string` (string), `case_sensitive?` (boolean), `output_format?` (string), `combination_length?` (integer), `ignore_characters?` (string), `character_set?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports a wide range of name formats, delimiters, and provides options for handling prefixes, suffixes, and middle names, ensuring precise extraction of the first name.

`full_name` (string), `delimiter?` (string), `ignore_middle_names?` (boolean), `handle_prefixes?` (boolean), `handle_suffixes?` (boolean), `case_sensitive?` (boolean)

### `film_actor_query`

An advanced tool for querying films based on actor involvement, with enhanced filtering options. It allows filtering by actor names, release year range, genres, director, language, and film rating, while maintaining compatibility with the original functionality.

`actors` (array), `release_year_range?` (object), `genres?` (array), `director?` (string), `language?` (string), `film_rating?` (string), `include_uncredited?` (boolean)

### `screenwriter_finder`

An advanced tool designed to find screenwriters based on their film credits and additional criteria. It allows users to search for screenwriters who have worked on specific films, with options to filter by genre, release year, and collaboration frequency, providing enhanced flexibility in querying and outputting results.

`film_titles` (array), `output_format?` (string), `genre?` (string), `release_year?` (integer), `collaboration_frequency?` (integer)

## task-066

[Вопрос 66](questions.md#task-066)

### `closest_palindrome_finder`

An advanced tool designed to find the closest palindrome number to a given year. It calculates the nearest palindrome before and after the specified year and returns the closest one. Additionally, it can search within a specified range of years and return multiple closest palindromes if desired.

`year` (integer), `include_current?` (boolean), `range?` (object), `return_count?` (integer)

### `relationship_finder`

An advanced tool designed to find and provide detailed information about personal and professional relationships of public figures. It accesses reliable databases and sources to ensure the accuracy of the information, and can handle complex relationship histories and contexts.

`person_name` (string), `relationship_type` (string), `date?` (string), `source_preference?` (array), `relationship_duration?` (string), `context?` (string)

### `sports_figure_bio_retriever`

An advanced tool designed to retrieve comprehensive biographical information about sports figures, including their date of birth, place of birth, career achievements, nationality, team affiliations, and notable awards.

`name` (string), `information_type` (array), `output_format?` (string), `detail_level?` (string), `time_period?` (object)

## task-067

[Вопрос 67](questions.md#task-067)

### `char_to_binary`

An advanced tool for converting characters to their binary code representation. It supports multiple encodings, batch processing, and provides extensive options for output customization.

`characters` (array), `encoding?` (string), `output_format?` (string), `delimiter?` (string)

### `enhanced_first_letter_extractor`

An advanced tool designed to extract the first letter from one or more given strings. It supports various string lengths, character sets, and encodings, providing enhanced flexibility for diverse use cases. The tool also includes options for case sensitivity and error handling.

`inputs` (array), `case_sensitive?` (boolean), `encoding?` (string), `error_handling?` (string), `default_character?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports various name formats and can be customized to accommodate different cultural naming conventions, including handling middle names, suffixes, and complex naming structures.

`full_name` (string), `delimiter?` (string), `ignore_titles?` (boolean), `handle_middle_names?` (boolean), `suffix_handling?` (boolean), `cultural_convention?` (string)

### `genealogy_query`

An advanced tool for querying detailed genealogical information about historical figures, focusing on a wide range of family relationships and enhanced search capabilities.

`figure_name` (string), `relationship_type` (string), `name_variations?` (boolean), `dataset_source?` (string), `date_range?` (object), `include_extended_family?` (boolean)

### `historical_relationship_finder`

An advanced tool designed to find and retrieve familial relationships of historical figures. It accesses a comprehensive database of historical records to provide accurate and context-specific information about family connections, considering various factors such as geographical region and source credibility.

`figure_name` (string), `relationship_type` (string), `time_period?` (string), `geographical_region?` (string), `source_credibility?` (string), `output_format?` (string)

## task-068

[Вопрос 68](questions.md#task-068)

### `book_author_lookup`

An advanced tool designed to find the author of a given book title. It searches through a comprehensive database of books and returns the author's name, ensuring accuracy and flexibility in handling different input formats. The tool now supports additional parameters to refine search results and output.

`book_title` (string), `fuzzy_search?` (boolean), `output_format?` (string), `language?` (string), `publication_year?` (integer)

### `education_lookup`

An advanced tool designed to retrieve comprehensive educational background information for individuals. It queries a database of biographical data to find detailed educational history, including degrees, institutions, and years of attendance.

`name` (string), `database_source` (string), `output_format?` (string), `include_incomplete?` (boolean), `degree_filter?` (array), `institution_filter?` (string), `year_range?` (object)

### `letter_counter`

An advanced tool for counting the number of letters in a given string, with enhanced options to customize the output, ignore specific characters or positions, and adjust case sensitivity.

`input` (string), `ignore_characters?` (array), `ignore_position?` (array), `output_format?` (string), `case_sensitive?` (boolean)

### `longest_word_finder`

An enhanced tool designed to find the longest word in a given string. It provides advanced options for handling punctuation, case sensitivity, ties in word length, custom delimiters, and detailed output information.

`input_string` (string), `ignore_punctuation?` (boolean), `case_sensitive?` (boolean), `handle_ties?` (string), `custom_delimiters?` (array), `include_numbers?` (boolean), `output_details?` (boolean)

## task-069

[Вопрос 69](questions.md#task-069)

### `enhanced_ascii_code_finder`

An advanced tool for finding ASCII and Unicode codes of given characters. It supports a broader range of character inputs, including Unicode, and offers enhanced output customization options.

`characters` (array), `output_format?` (string), `handle_non_ascii?` (boolean), `error_message?` (string)

### `extract_first_letter`

An enhanced tool designed to extract the first letter from one or more given strings. It handles various input types, offers extensive customization options, and supports batch processing.

`inputs` (array), `case_sensitive?` (boolean), `output_format?` (string), `ignore_non_alpha?` (boolean), `default_character?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports customization for different name formats, delimiters, and additional name components like middle names, prefixes, and suffixes. It also offers options for case sensitivity and whitespace trimming.

`full_name` (string), `delimiter?` (string), `output_format?` (string), `include_middle_name?` (boolean), `case_sensitive?` (boolean), `trim_whitespace?` (boolean)

### `genealogy_lookup`

An advanced tool designed to retrieve detailed genealogical information about historical figures, focusing on various familial relationships. It supports flexible name matching, time period filtering, and geographical context to handle complex queries for historical figures.

`person_name` (string), `relationship_type` (string), `name_variants?` (boolean), `output_format?` (string), `time_period?` (string), `geographical_location?` (string)

### `historical_relationship_finder`

An advanced tool designed to find and analyze familial relationships of historical figures, offering detailed insights into their family connections with enhanced contextual parameters.

`figure_name` (string), `relationship_type` (string), `historical_period?` (string), `geographical_region?` (string), `include_extended_family?` (boolean), `output_format?` (string)

## task-070

[Вопрос 70](questions.md#task-070)

### `count_repeated_letters`

An advanced tool for counting repeated characters in a string, with enhanced options for case sensitivity, character filtering, and detailed output customization.

`input` (string), `case_sensitive?` (boolean), `ignore_characters?` (array), `min_repetition?` (integer), `output_format?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports a wide range of naming conventions and formats, including names with hyphens, spaces, prefixes, and suffixes. The tool offers enhanced flexibility and control over the extraction process.

`full_name` (string), `delimiter?` (string), `handle_hyphenated?` (boolean), `include_prefixes?` (boolean), `include_suffixes?` (boolean), `handle_middle_names?` (boolean)

### `genealogy_query`

An advanced tool designed to query genealogical databases to find a wide range of familial relationships, such as identifying parents, siblings, grandparents, and children of a given individual.

`individual_name` (string), `relationship_type` (string), `data_source` (array), `name_variants?` (boolean), `date_of_birth?` (string), `location?` (string), `historical_context?` (string)

### `historical_relationship_finder`

An advanced tool designed to retrieve and analyze familial relationships of historical figures by searching through genealogical and historical databases, with enhanced capabilities for temporal and geographical specificity.

`figure_name` (string), `relationship_type` (string), `database_source?` (string), `name_variants?` (boolean), `time_period?` (string), `geographical_context?` (string)

## task-071

[Вопрос 71](questions.md#task-071)

### `book_author_finder`

An advanced tool designed to find the author of a given book title. It supports flexible search options, including language and publication year filtering, and can handle variations in input.

`title` (string), `case_sensitive?` (boolean), `exact_match?` (boolean), `max_results?` (integer), `language?` (string), `publication_year?` (integer), `author_nationality?` (string)

### `find_longest_word`

An advanced tool designed to identify the longest word(s) in a given string. It offers options for handling punctuation, case sensitivity, language-specific rules, and custom delimiters.

`input_string` (string), `ignore_punctuation?` (boolean), `case_sensitive?` (boolean), `language?` (string), `hyphenated_words?` (boolean), `custom_delimiters?` (array), `return_all_longest?` (boolean)

### `historical_figure_info`

An advanced tool designed to retrieve comprehensive biographical information about historical figures. It includes details on education, career, achievements, personal life, and historical impact, accessing diverse structured data sources to provide accurate and contextually relevant information.

`name` (string), `information_type` (string), `context?` (object), `output_format?` (string), `data_source?` (string)

## task-072

[Вопрос 72](questions.md#task-072)

### `count_repeated_letters`

An advanced tool designed to count the number of repeated letters in a given string, with options for case sensitivity, ignoring specific characters, setting a minimum repetition threshold, and output customization.

`input` (string), `case_sensitive?` (boolean), `output_format?` (string), `ignore_characters?` (string), `min_repetitions?` (integer)

### `extract_last_name`

A comprehensive tool designed to extract the last name from a full name string. It supports a wide range of naming conventions and formats, including hyphenated names, suffixes, compound last names, and international naming conventions. The tool can also provide detailed output options, such as the position of the last name in the string or handling multiple last names.

`full_name` (string), `name_format?` (string), `output_format?` (string), `include_position?` (boolean), `handle_multiple_last_names?` (boolean)

### `genealogy_query`

An advanced tool designed to retrieve comprehensive genealogical information, focusing on identifying the parents and other family members of historical figures. It can handle queries for various figures and provide detailed lineage and related historical context.

`figure_name` (string), `title?` (string), `time_period?` (object), `output_format?` (string), `include_siblings?` (boolean), `include_children?` (boolean), `include_significant_events?` (boolean)

### `historical_family_query`

An advanced tool designed to query and retrieve detailed familial relationships of historical figures from genealogical and historical databases, with enhanced options for specificity and accuracy.

`figure_name` (string), `relationship_type` (string), `data_sources` (array), `name_variations?` (boolean), `time_period?` (object), `data_accuracy?` (string)

## task-073

[Вопрос 73](questions.md#task-073)

### `actor_identifier`

An advanced tool designed to identify actors who played specific characters in TV shows. It searches through an extensive database of TV series, characters, and actors, offering enhanced search capabilities and accuracy.

`character_name` (string), `show_name` (string), `case_sensitive?` (boolean), `exact_match?` (boolean), `year?` (integer), `genre?` (string), `actor_attributes?` (object), `fuzzy_match?` (boolean)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports various name formats, multiple delimiters, and offers enhanced options for handling case sensitivity and common name prefixes or suffixes.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `handle_prefixes?` (boolean), `handle_suffixes?` (boolean), `international_support?` (boolean)

### `role_identifier`

An advanced tool designed to identify the roles played by actors in specific TV shows or movies. It offers enhanced options for handling variations in names and titles, ensuring accurate retrieval of information, and allows for more detailed queries.

`actor_name` (string), `production_title` (string), `release_year?` (integer), `genre?` (string), `role_type?` (string), `fuzzy_matching?` (boolean), `phonetic_matching?` (boolean), `output_format?` (string)

### `string_length_counter`

An advanced tool designed to count the total number of letters in a given string, with enhanced options to customize the counting process by ignoring specific characters, positions, or types of characters, and providing detailed output statistics.

`input` (string), `ignore_characters?` (array), `ignore_position?` (array), `case_sensitive?` (boolean), `ignore_digits?` (boolean), `count_types?` (array), `output_format?` (string)

## task-074

[Вопрос 74](questions.md#task-074)

### `find_closest_palindrome`

An enhanced tool designed to find the closest palindrome number to a given integer. It checks numbers incrementally above and below the input until a palindrome is found. The tool now supports additional features such as specifying a search range and returning the distance to the closest palindrome.

`number` (integer), `prefer_lower?` (boolean), `search_range?` (integer), `return_distance?` (boolean)

### `historical_event_identifier`

An advanced tool for identifying historical figures or events based on a given year or event name. It provides comprehensive information about the relevant historical context, including event type and significance.

`event_name` (string), `year` (integer), `country?` (string), `output_format?` (string), `event_type?` (string), `significance_level?` (integer), `related_figures?` (array)

### `historical_figure_info`

An advanced tool for retrieving detailed biographical information about historical figures, including birth and death details, nationality, occupation, and notable works.

`name` (string), `information_type` (string), `output_format?` (string)

## task-075

[Вопрос 75](questions.md#task-075)

### `biographical_info_retriever`

An advanced tool designed to retrieve comprehensive biographical information about notable figures, including detailed personal relationships and historical context. It accesses a vast and reliable database to provide precise and current information.

`name` (string), `information_type?` (array), `allow_multiple_results?` (boolean), `case_sensitive?` (boolean), `date_range?` (object), `source_preference?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports various name formats, including middle names and initials, and offers extensive options for output customization and error handling.

`full_name` (string), `output_format?` (string), `handle_special_characters?` (boolean), `error_handling?` (string), `include_middle_name?` (boolean), `initial_handling?` (string)

### `film_info_retriever`

An advanced tool for retrieving comprehensive information about films, including directors, cast, release dates, genres, runtimes, ratings, and more. It supports querying by film title and can handle various film-related queries with enhanced search capabilities.

`film_title` (string), `information_type?` (string), `language?` (string), `alternative_titles?` (boolean), `year_of_release?` (integer), `country_of_origin?` (string), `multiple_titles?` (array)

### `longest_alphabetical_substring`

An advanced tool designed to find the longest substring of consecutive letters in alphabetical order within a given string. It supports case sensitivity, multiple alphabets, and offers detailed output customization.

`input_string` (string), `case_sensitive?` (boolean), `alphabet?` (string), `output_format?` (string), `include_position?` (boolean)

## task-076

[Вопрос 76](questions.md#task-076)

### `biographical_info_retriever`

An advanced tool designed to retrieve detailed biographical information about historical figures, including a wide range of personal and professional relationships. It accesses an extensive database and offers flexible query options with enhanced customization features.

`name` (string), `relationship_type?` (string), `historical_context?` (boolean), `output_format?` (string), `time_period?` (string), `include_professional_details?` (boolean)

### `enhanced_combined_length_calculator`

An advanced tool for calculating the combined length of multiple strings with enhanced input validation and output customization options. It supports additional features such as duplicate name handling, whitespace management, and statistical summaries.

`names` (array), `output_format?` (string), `ignore_duplicates?` (boolean), `trim_whitespace?` (boolean), `weighting_factors?` (array), `statistical_summary?` (boolean)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It handles various name formats, delimiters, and complex structures, ensuring accurate extraction. The tool also offers options for case sensitivity and special character handling.

`full_name` (string), `delimiter?` (string), `ignore_prefixes?` (boolean), `case_sensitive?` (boolean), `handle_special_characters?` (boolean), `include_middle_names?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It handles names with multiple components, supports middle names, and provides options for different output formats. It also incorporates locale-specific rules for accurate last name extraction.

`full_name` (string), `output_format?` (string), `include_middle_names?` (boolean), `locale?` (string), `handle_single_word?` (boolean)

### `family_relationship_finder`

An advanced tool designed to identify and analyze familial relationships within a given family tree or genealogical dataset. It supports complex queries about a wide range of relationships and is highly adaptable to various historical, cultural, and genealogical contexts.

`person_name` (string), `relationship_type` (string), `historical_context?` (string), `data_source?` (string), `generation_depth?` (integer), `relationship_strength?` (string)

## task-077

[Вопрос 77](questions.md#task-077)

### `ascii_converter`

An advanced tool for converting characters to their ASCII codes, supporting a broader range of characters and offering enhanced output customization options, including multiple formats and encoding styles.

`characters` (array), `output_format?` (string), `encoding_style?` (string), `delimiter?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports various name formats and provides extensive customization options, including handling middle names, prefixes, and suffixes.

`full_name` (string), `delimiter?` (string), `ignore_case?` (boolean), `include_middle_name?` (boolean), `prefix_handling?` (boolean), `suffix_handling?` (boolean)

### `extract_last_letter_v2`

An enhanced tool designed to extract the last letter of a given string, with advanced options for handling various input scenarios, including empty strings, special characters, and different character types. It provides additional parameters for more precise control over the extraction process.

`input` (string), `ignore_special_characters?` (boolean), `character_set?` (string), `custom_character_set?` (string), `case_sensitive?` (boolean)

### `founder_identifier`

An advanced tool designed to identify the founders of organizations, including political parties, companies, and other entities. It accesses a comprehensive database of historical and factual information, offering enhanced capabilities to handle multiple founders, historical context, and detailed profiles.

`organization_name` (string), `organization_type?` (string), `language?` (string), `output_format?` (string), `founder_count?` (integer), `time_period?` (string)

### `political_affiliation_finder`

An advanced tool for identifying the political party of a given individual. It searches through a comprehensive database of political figures and returns the party affiliation, with enhanced search capabilities and output options.

`name` (string), `country?` (string), `date_of_birth?` (string), `occupation?` (string), `fuzzy_search?` (boolean), `fuzzy_sensitivity?` (integer), `output_format?` (string), `confidence_score?` (boolean)

## task-078

[Вопрос 78](questions.md#task-078)

### `advanced_character_counter`

An enhanced tool for counting occurrences of specific characters or patterns in strings. It supports multiple strings, customizable output formats, and advanced counting options.

`input` (array), `characters` (array), `case_sensitive?` (boolean), `output_format?` (string), `count_mode?` (string)

### `biographical_info_retriever`

An advanced tool designed to retrieve comprehensive biographical and familial information about public figures. It supports detailed queries about relationships, personal details, and historical context.

`person_name` (string), `relationship_type` (string), `output_format?` (string), `include_historical_context?` (boolean), `date_of_interest?` (string)

### `extract_name_component`

A versatile tool designed to extract specific components (first name, middle name, last name) from a full name string. It supports various name formats, delimiters, and cultural naming conventions.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `component?` (string), `handle_prefix_suffix?` (boolean), `cultural_convention?` (string)

### `movie_cast_lookup`

An advanced tool for retrieving detailed cast information from movies. It enables users to find actors based on character names, movie titles, and additional criteria such as release year, genre, and director, with options for comprehensive details.

`movie_title` (string), `character_name` (string), `include_additional_info?` (boolean), `title_variants?` (array), `release_year?` (integer), `genre?` (string), `director?` (string)

## task-079

[Вопрос 79](questions.md#task-079)

### `chemist_identifier`

An advanced tool designed to identify chemists based on their contributions, nationality, era, and other relevant attributes. It provides a comprehensive query system to accommodate various types of input related to historical and contemporary figures in chemistry, with enhanced search and output capabilities.

`query` (string), `nationality?` (string), `contribution?` (string), `era?` (string), `field_of_study?` (string), `output_format?` (string), `include_awards?` (boolean)

### `historical_biography_retriever`

An advanced tool designed to retrieve comprehensive biographical data of historical figures, focusing on their life events, contributions, and contextual details. It supports detailed queries about individuals from various fields, time periods, and geographical locations.

`name` (string), `field_of_contribution?` (string), `event_type?` (string), `year_range?` (array), `geographical_context?` (string), `detailed_time_specification?` (object)

### `reverse_number`

An advanced tool designed to reverse the order of digits in a given number. It supports various numeric formats, including integers, decimals, and scientific notation, and handles edge cases like negative numbers and leading zeros. The tool offers additional options for output formatting and numeric system compatibility.

`number` (string), `preserve_sign?` (boolean), `output_format?` (string), `numeric_system?` (string)

## task-080

[Вопрос 80](questions.md#task-080)

### `advanced_string_concatenator`

An enhanced tool designed to concatenate multiple strings with advanced options for separators, case transformation, and handling of empty strings, while also allowing for prefix and suffix additions.

`strings` (array), `separator?` (array), `ignore_empty?` (boolean), `case_transformation?` (string), `prefix?` (string), `suffix?` (string)

### `extract_character`

An enhanced tool for extracting specific characters from strings based on their position. It now supports multiple indices, negative indexing for reverse extraction, and additional configurations for case sensitivity and whitespace trimming.

`input` (string), `position` (string), `custom_index?` (integer), `indices?` (array), `case_sensitive?` (boolean), `trim_whitespace?` (boolean)

### `extract_first_name`

A versatile tool designed to extract the first name from a full name string. It supports names with multiple components and can be customized for various naming conventions, including handling middle names, suffixes, and international formats. The tool is capable of ignoring titles and suffixes, ensuring accurate extraction of the first name.

`full_name` (string), `delimiter?` (string), `ignore_titles?` (boolean), `ignore_suffixes?` (boolean), `handle_middle_names?` (boolean), `locale?` (string)

### `extract_last_name`

An advanced tool for extracting the last name from a full name string. It supports multiple name formats, customizable delimiters, and naming conventions, with enhanced flexibility for middle names and title recognition.

`full_name` (string), `delimiter?` (array), `ignore_titles?` (boolean), `naming_convention?` (string), `include_middle_names?` (boolean), `error_handling?` (string)

### `first_letter_extractor_v2`

An enhanced tool designed to extract the first letter of a given string with advanced options for multilingual support, character set specification, and comprehensive edge case handling.

`input` (string), `ignore_non_alphabetic?` (boolean), `case_sensitive?` (boolean), `language?` (string), `character_set?` (string), `handle_empty_string?` (string)

### `historical_genealogy_lookup`

An advanced tool designed to retrieve detailed genealogical information about historical figures, focusing on a wide range of family relationships and additional historical context.

`figure_name` (string), `relationship_type` (string), `historical_period?` (string), `birth_place?` (string), `death_place?` (string), `output_format?` (string), `include_biographical_notes?` (boolean)

### `historical_relationship_finder`

An advanced tool designed to retrieve and analyze familial relationships of historical figures, with a specialization in ancient Egyptian pharaohs. It provides comprehensive information about family ties, supports complex queries about various types of relationships, and offers insights based on multiple data sources.

`figure_name` (string), `relationship_type` (string), `data_source?` (string), `output_format?` (string), `time_period?` (string), `include_extended_family?` (boolean)

## task-081

[Вопрос 81](questions.md#task-081)

### `advanced_arithmetic_calculator`

An advanced tool for performing a wide range of arithmetic operations, including addition, subtraction, multiplication, division, exponentiation, and modulus. It supports various input types, output formatting options, and precision settings.

`operation` (string), `operands` (array), `output_format?` (string), `precision?` (integer), `error_handling?` (string)

### `birth_year_lookup`

An advanced tool designed to retrieve the birth year of individuals based on their names. It can handle queries for various people and provides options to refine searches in case of ambiguous results. The tool now supports additional parameters for middle names, birth year range, and confidence levels to improve accuracy and specificity.

`name` (string), `middle_name?` (string), `context?` (string), `exact_match?` (boolean), `birth_year_range?` (array), `confidence_level?` (number), `output_format?` (string)

### `literary_info_retriever`

An advanced tool for retrieving comprehensive information about literary works and their authors. It supports detailed queries about collections, novels, and other literary forms, providing extensive author information, publication details, and more.

`title` (string), `author_info?` (boolean), `publication_year?` (boolean), `genre?` (boolean), `language?` (boolean), `edition?` (boolean), `literary_awards?` (boolean)

### `reverse_order`

An advanced tool for reversing the order of characters in strings or digits in numbers. It supports various input types and offers extensive customization options for output format, including strings, numbers, arrays, and JSON objects. The tool also allows users to specify character sets to exclude from reversal, enhancing its versatility.

`input` (string), `output_format?` (string), `exclude_characters?` (string)

## task-082

[Вопрос 82](questions.md#task-082)

### `consonant_counter`

An advanced tool for counting consonants in a given string. It supports customization of consonant definitions, language-specific rules, and offers detailed counting options. The tool can handle various alphabets and provides flexibility in counting methods.

`input` (string), `consonant_set?` (array), `case_sensitive?` (boolean), `language_rules?` (string), `exclude_characters?` (array), `count_unique?` (boolean), `detailed_statistics?` (boolean)

### `extract_name_component`

A versatile tool designed to extract specific components from a full name string, such as the first name, middle name, or last name. It handles various name formats and offers extensive customization options.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `output_format?` (string), `component?` (string), `include_prefix?` (boolean)

### `founder_identifier`

An advanced tool designed to identify the founder(s) of a specified political party or organization, providing detailed information about their roles and contributions. It accesses an extensive database of political figures and organizations to deliver comprehensive and accurate information.

`party_name` (string), `include_multiple_founders?` (boolean), `historical_context?` (boolean), `founder_roles?` (boolean), `time_period?` (string), `geographical_region?` (string), `political_climate?` (boolean)

### `political_affiliation_finder`

An advanced tool designed to find the political party affiliation of individuals based on their names, with enhanced accuracy through additional contextual parameters and improved search algorithms. It supports fuzzy searching, handles variations in name spelling, and offers multiple output formats.

`name` (string), `country?` (string), `age?` (integer), `region?` (string), `fuzzy_search?` (boolean), `search_algorithm?` (string), `output_format?` (string)

## task-083

[Вопрос 83](questions.md#task-083)

### `adaptation_finder`

An advanced tool designed to identify plays adapted into films and associated with specific musical arrangements. It supports comprehensive searches for adaptations, cross-referencing with musical compositions, and provides detailed insights into the adaptation process.

`play_title?` (string), `film_title?` (string), `musical_arrangement` (string), `year_of_adaptation?` (integer), `genre?` (string), `composer?` (string), `output_format?` (string)

### `author_lookup`

An enhanced tool for retrieving the author of specified literary works. It supports advanced search capabilities, handles variations in title input, and allows for filtering by language and publication year.

`title` (array), `case_sensitive?` (boolean), `allow_partial_match?` (boolean), `output_format?` (string), `language?` (string), `publication_year?` (integer)

### `enhanced_combined_length_calculator`

An advanced tool for calculating the combined length of multiple strings with enhanced input validation, output customization, and additional features such as character encoding support and detailed output statistics.

`input` (array), `output_format?` (string), `character_encoding?` (string), `ignore_whitespace?` (boolean)

### `extract_first_name`

An advanced tool for extracting the first name from a full name string. It supports multiple input formats and can handle names with middle names, initials, prefixes, and suffixes. The tool offers flexible output formats and enhanced customization options.

`names` (array), `include_prefix?` (boolean), `include_suffix?` (boolean), `output_format?` (string), `case_sensitive?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports various name formats, including international and complex structures, and provides extensive customization options.

`full_name` (string), `delimiter?` (string), `ignore_titles?` (boolean), `case_sensitive?` (boolean), `handle_hyphenated?` (boolean), `include_suffixes?` (boolean), `international_format?` (boolean)

## task-084

[Вопрос 84](questions.md#task-084)

### `advanced_string_concatenator`

An enhanced tool for concatenating multiple inputs into a single string. It supports various data types, provides advanced options for customizing the concatenation process, and includes error handling for invalid inputs.

`inputs` (array), `delimiter?` (string), `convert_numbers?` (boolean), `trim_whitespace?` (boolean), `case_conversion?` (string), `error_handling?` (string)

### `first_digit_extractor_v2`

An advanced tool designed to extract the first digit from a given numeric input. It supports various formats including integers, decimals, and scientific notation, and provides options for handling special cases like negative numbers, leading zeros, and different digit extraction strategies.

`number` (string), `ignore_sign?` (boolean), `strip_leading_zeros?` (boolean), `scientific_notation?` (boolean), `extraction_strategy?` (string)

### `journal_metadata_retriever`

An advanced tool designed to retrieve comprehensive metadata about journals, including detailed publisher information, impact factors, ISSN, and subject areas. It is capable of querying databases or APIs to provide accurate, current, and historical details about various publications.

`journal_name` (string), `include_history?` (boolean), `output_format?` (string), `metadata_type?` (array), `date_range?` (object), `publisher_filter?` (string), `subject_area_filter?` (string)

### `last_digit_extractor`

An advanced tool designed to extract the last digit(s) from a given number. It supports various input types, including integers, strings, and decimals, and provides options for handling edge cases such as non-numeric characters. Users can specify the number of digits to extract and choose whether to ignore signs or decimal points.

`number` (string), `ignore_sign?` (boolean), `output_format?` (string), `digits_to_extract?` (integer), `ignore_decimal?` (boolean), `handle_non_numeric?` (string)

### `organization_founding_date_retriever`

An advanced tool designed to retrieve the founding dates of a wide range of organizations, including educational institutions, corporations, and non-profits. It accesses an extensive database of historical and current data to provide accurate and detailed information.

`organization_name` (string), `name_variations?` (array), `output_format?` (string), `organization_type?` (string), `location?` (string), `confidence_level?` (number)

## task-085

[Вопрос 85](questions.md#task-085)

### `character_counter`

An advanced tool for counting occurrences of specified characters in one or more strings. It supports counting multiple characters, offers detailed output statistics, and includes options for case sensitivity and output customization.

`input` (array), `characters` (array), `case_sensitive?` (boolean), `output_format?` (string), `ignore_whitespace?` (boolean)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports a variety of naming conventions, including handling of middle names, prefixes, and suffixes, and provides options for trimming whitespace and normalizing name formats.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `handle_special_characters?` (boolean), `trim_whitespace?` (boolean), `normalize_format?` (boolean), `include_middle_name?` (boolean), `handle_prefix_suffix?` (boolean)

### `family_relationship_lookup`

An advanced tool designed to retrieve and analyze familial relationships from a comprehensive database, focusing on identifying parentage, sibling connections, and extended family ties. It offers detailed insights into family structures and histories.

`individual_name` (string), `relationship_type?` (string), `include_extended_info?` (boolean), `date_range?` (object), `location_filter?` (string)

### `film_director_lookup`

An advanced tool for retrieving detailed information about the director of a specified film. It supports various input formats, handles alternative titles and languages, and offers additional search and output options.

`film_title` (string), `language?` (string), `alternative_titles?` (boolean), `output_format?` (string), `release_year?` (integer), `director_nationality?` (string)

## task-086

[Вопрос 86](questions.md#task-086)

### `film_character_search`

An advanced tool designed to search for films based on producer, character names, release year, and genre. It provides functionalities to filter films by producer, character, release year, and genre, ensuring accurate and relevant results. Additionally, it allows sorting of results based on different criteria.

`producer_name` (string), `character_name` (string), `release_year?` (integer), `genre?` (string), `sort_by?` (string)

### `movie_sequel_finder`

An advanced tool for finding detailed information about movie sequels, including their release year. It supports complex queries for various movies, allowing users to filter results by genre, director, and more, while providing accurate and comprehensive release information.

`movie_title` (string), `sequel_number?` (integer), `include_remakes?` (boolean), `output_format?` (string), `genre_filter?` (string), `director_filter?` (string)

### `prime_factorizer`

An advanced tool for calculating the prime factors of a given integer. It efficiently decomposes the number into its prime components, handles special cases, and offers enhanced customization options for output and performance.

`number` (integer), `include_multiplicity?` (boolean), `output_format?` (string), `max_factor_limit?` (integer), `performance_mode?` (string), `error_handling?` (string)

### `sum_calculator`

An enhanced tool designed to calculate the sum of a list of numbers, supporting both integers and floating-point numbers. It provides options for handling different input types, edge cases, and output formats, including rounding options for floating-point results.

`numbers` (array), `output_format?` (string), `rounding?` (object)

## task-087

[Вопрос 87](questions.md#task-087)

### `enhanced_combined_length_calculator`

An advanced tool for calculating the combined length of multiple strings, supporting various character encodings, detailed normalization options, and multiple output formats for comprehensive analysis.

`names` (array), `normalize?` (object), `output_format?` (string), `encoding?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It handles names with special characters, varying formats, and can manage prefixes, suffixes, and common name variations.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `prefixes?` (array), `suffixes?` (array), `nickname_handling?` (boolean)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports names with multiple parts, special characters, prefixes, and suffixes, ensuring accurate extraction across various naming conventions. The tool offers enhanced flexibility with delimiters and improved error handling.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `handle_prefix_suffix?` (boolean), `error_handling?` (string)

### `genealogy_search`

An advanced tool designed to search and retrieve comprehensive genealogical information about historical figures. It handles variations in spelling and naming conventions, provides detailed historical context, and allows for time period specificity.

`name` (string), `source_preference?` (array), `spelling_variations?` (boolean), `contextual_information?` (boolean), `time_period?` (string), `detailed_context?` (boolean)

### `historical_genealogy_lookup`

An advanced tool designed to retrieve comprehensive genealogical information about historical figures, focusing on parentage, lineage, and significant life events. It is capable of querying multiple historical databases, handling variations in name spellings, and providing detailed output customization.

`figure_name` (string), `database_sources` (array), `name_variations?` (boolean), `output_format?` (string), `include_life_events?` (boolean), `query_depth?` (integer), `date_range?` (object)

## task-088

[Вопрос 88](questions.md#task-088)

### `biographical_relationship_extractor`

An advanced tool designed to extract and analyze familial relationships from biographical data of public figures. It can retrieve detailed information about various relatives, including parents, siblings, spouses, and extended family members, with options to filter by time periods and specific life events.

`person_name` (string), `relationship_type` (string), `data_source?` (string), `output_format?` (string), `time_period?` (string), `event_filter?` (string)

### `count_repeated_letters`

An enhanced tool designed to count the number of repeated letters in a given string. It offers options for case sensitivity, output customization, and additional features such as ignoring specific characters and providing detailed repetition statistics.

`input` (string), `case_sensitive?` (boolean), `output_format?` (string), `ignore_characters?` (string), `only_alphabetic?` (boolean)

### `extract_first_name`

An advanced tool designed to extract the first name from a given full name string. It supports various name structures, including middle names and prefixes, and offers enhanced output customization options.

`full_name` (string), `output_format?` (string), `case_sensitive?` (boolean), `handle_middle_names?` (boolean), `prefix_handling?` (boolean), `special_character_handling?` (boolean), `international_format?` (boolean)

### `relationship_finder`

An advanced tool designed to find and analyze relationships between individuals, such as spouses, parents, siblings, or children, using structured datasets. It supports various query types, handles ambiguities in names, and offers enhanced search capabilities.

`individual_name` (string), `relationship_type` (string), `data_sources` (array), `name_variants?` (array), `output_format?` (string), `date_range?` (object), `relationship_strength?` (boolean)

## task-089

[Вопрос 89](questions.md#task-089)

### `enhanced_combined_length_calculator`

An advanced tool for calculating the combined length of multiple strings. It offers enhanced options for ignoring specific characters or positions, handling whitespace and special characters, case sensitivity, and customizing the output format.

`input` (array), `ignore_characters?` (array), `ignore_position?` (array), `case_sensitive?` (boolean), `handle_whitespace?` (string), `special_characters?` (boolean), `output_format?` (string)

### `extract_last_name`

A tool designed to extract the last name from a full name string. It supports various naming conventions, including international formats, and provides options for handling middle names, multiple last names, prefixes, and suffixes.

`full_name` (string), `delimiter?` (string), `output_format?` (string), `handle_prefixes?` (boolean), `handle_suffixes?` (boolean), `international_support?` (boolean)

### `extract_name_component`

A versatile tool designed to extract specific components from a full name string, such as first name, middle name, or last name. It handles various name formats and provides extensive customization options.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `output_format?` (string), `component?` (string), `include_prefixes?` (boolean)

### `founder_identifier`

An advanced tool for identifying the founders of organizations, including political parties, companies, non-profits, and other entities. It accesses a comprehensive database to provide accurate historical data, with enhanced search capabilities and detailed results.

`organization_name` (string), `organization_type?` (string), `case_sensitive?` (boolean), `include_variations?` (boolean), `founding_year_range?` (object), `geographical_location?` (string), `include_co_founders?` (boolean)

### `political_affiliation_lookup`

An advanced tool designed to retrieve the political party affiliation of one or more individuals. It accesses a comprehensive database of political figures and their affiliations, providing accurate and current information. The tool now includes additional parameters to enhance its functionality.

`names` (array), `date?` (string), `country?` (string), `role?` (string), `party_ideology?` (string)

## task-090

[Вопрос 90](questions.md#task-090)

### `advanced_string_concatenator`

An enhanced tool for concatenating multiple strings with advanced options for delimiters, prefix/suffix addition, and case transformation. It provides greater flexibility in handling diverse string inputs and complex edge cases.

`strings` (array), `delimiter?` (string), `prefix?` (string), `suffix?` (string), `case_transformation?` (string)

### `enhanced_family_relationship_finder`

An advanced tool for retrieving a wide range of family relationships from structured datasets. It supports queries for historical and contemporary figures, offering detailed and customizable results.

`person_name` (string), `relationship_type` (string), `data_source?` (string), `output_format?` (string), `include_details?` (boolean), `max_results?` (integer)

### `extract_first_letter`

An advanced tool designed to extract the first letter of a given name or string, with enhanced options for handling special characters, case sensitivity, multi-language support, and customizable normalization techniques.

`input` (string), `case_sensitive?` (boolean), `normalize?` (boolean), `language_support?` (string), `ignore_characters?` (array), `normalization_technique?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It handles various name formats, special characters, and cultural naming conventions. The tool offers enhanced flexibility with additional parameters for complex name structures.

`full_name` (string), `ignore_prefixes?` (boolean), `ignore_suffixes?` (boolean), `case_sensitive?` (boolean), `handle_middle_names?` (boolean), `handle_compound_names?` (boolean), `output_format?` (string)

### `extract_last_letter`

An advanced tool for extracting the last letter of given strings. It supports multiple inputs, provides options for handling special cases, and offers enhanced output customization.

`input` (array), `ignore_whitespace?` (boolean), `output_format?` (string), `handle_empty_strings?` (string), `non_alphabetic_handling?` (string)

### `extract_last_name`

An advanced tool for extracting the last name from a full name string. It supports various name formats, cultural naming conventions, and complex naming scenarios such as middle names, suffixes, and compound last names.

`full_name` (string), `name_format?` (string), `custom_delimiter?` (string), `include_middle_names?` (boolean), `handle_suffixes?` (boolean), `compound_last_name?` (boolean)

### `family_relationship_finder`

An advanced tool designed to find and analyze familial relationships of individuals, such as parents, siblings, and other relatives, by searching through structured genealogical data. It supports complex queries and multiple data sources to enhance accuracy and comprehensiveness.

`individual_name` (string), `relationship_type` (string), `data_sources` (array), `case_sensitive?` (boolean), `date_of_birth?` (string), `location?` (string)

## task-091

[Вопрос 91](questions.md#task-091)

### `biographical_relationship_finder`

An advanced tool designed to retrieve detailed biographical relationship information for a given individual, including a wider range of personal and professional connections, with enhanced filtering and data source options.

`person_name` (string), `relationship_type?` (string), `data_source?` (string), `include_historical?` (boolean), `max_results?` (integer), `date_range?` (object), `location?` (string)

### `enhanced_unique_letter_counter`

An advanced tool designed to count the number of unique letters in a given string. It provides extensive options to customize the input, handle different character sets, and return detailed statistics.

`input` (string), `case_sensitive?` (boolean), `include_non_alpha?` (boolean), `character_set?` (string), `ignore_characters?` (string), `return_statistics?` (boolean)

### `extract_last_name`

An advanced tool for extracting the last name from a full name string. It supports various name formats, delimiters, and complex name structures, including middle names, suffixes, and multiple last names. It also offers options for handling inconsistent delimiters and case sensitivity.

`full_name` (string), `delimiter?` (string), `last_name_position?` (string), `custom_index?` (integer), `handle_middle_names?` (boolean), `case_sensitive?` (boolean), `multiple_last_names?` (boolean), `suffix_handling?` (boolean), `inconsistent_delimiters?` (boolean)

### `movie_director_finder`

An advanced tool designed to find the director of a specified movie. It searches a comprehensive database of movies and returns the director's name, accommodating variations in title input and offering enhanced filtering options for more precise results.

`movie_title` (string), `title_variation_handling?` (boolean), `language_filter?` (string), `year_filter?` (integer), `genre_filter?` (string), `country_filter?` (string), `exact_match?` (boolean)

## task-092

[Вопрос 92](questions.md#task-092)

### `biographical_relationship_query`

An advanced tool designed to query biographical databases for detailed personal relationship information, such as identifying the spouse, partner, or other familial connections of a given individual, with enhanced contextual parameters.

`individual_name` (string), `relationship_type` (string), `data_source?` (string), `date_range?` (object), `location?` (string), `cultural_context?` (string)

### `extract_last_name`

An advanced tool designed to extract the last name from a full name string. It supports various naming conventions, including international and compound last names, and handles edge cases like single-word names or names with prefixes and suffixes.

`full_name` (string), `ignore_prefixes?` (boolean), `ignore_suffixes?` (boolean), `output_format?` (string), `handle_compound_names?` (boolean), `international_support?` (boolean), `custom_prefixes?` (array), `custom_suffixes?` (array)

### `film_info_retriever`

An advanced tool designed to retrieve comprehensive information about films, including directors, release dates, cast members, genres, box office earnings, ratings, and runtime. It supports complex queries for various film-related data points, allowing for refined searches by year, genre, and language.

`film_title` (string), `info_type?` (array), `exact_match?` (boolean), `language?` (string), `year?` (integer), `genre_filter?` (string)

### `reverse_string`

A versatile tool designed to reverse the order of characters in a given string. It offers advanced customization options, including ignoring specific characters or positions, reversing only certain segments, handling case sensitivity, and specifying output delimiters.

`input` (string), `ignore_characters?` (array), `ignore_position?` (array), `output_format?` (string), `reverse_segments?` (array), `case_sensitive?` (boolean), `delimiter?` (string)

## task-093

[Вопрос 93](questions.md#task-093)

### `biographical_relationship_finder`

An advanced tool designed to retrieve familial relationships from a biographical database, capable of identifying a wide range of familial connections for specified individuals, with enhanced querying and output options.

`individual_name` (string), `relationship_type?` (string), `data_source?` (string), `output_format?` (string), `date_filter?` (string), `location_filter?` (string), `include_extended_family?` (boolean)

### `enhanced_movie_info_retriever`

An advanced tool for retrieving detailed information about movies, including directors, release dates, cast members, genres, box office performance, awards, and reviews. It accesses an extensive film database to provide accurate and relevant information.

`movie_title` (string), `info_type` (string), `language?` (string), `year?` (integer), `year_range?` (object), `cast_role?` (string)

### `enhanced_unique_letter_counter`

An advanced tool designed to count the number of unique alphabetic characters in a given string. It offers options for case sensitivity, character filtering, language-specific alphabet considerations, and detailed output formats.

`input_string` (string), `case_sensitive?` (boolean), `ignore_non_alpha?` (boolean), `language?` (string), `output_format?` (string), `include_digits?` (boolean)

### `extract_first_name`

An advanced tool for extracting the first name from a full name string. It supports various naming conventions, formats, and cultural differences. The tool can handle middle names, prefixes, and suffixes, and provides flexible delimiter options.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `include_middle_name?` (boolean), `handle_prefix_suffix?` (boolean), `cultural_convention?` (string)

## task-094

[Вопрос 94](questions.md#task-094)

### `enhanced_family_relationship_query`

An advanced tool designed to retrieve comprehensive family relationship information, focusing on identifying the children of a given individual. It supports queries for various individuals and provides options for additional details, relationship types, and filtering by age or location.

`individual_name` (string), `include_details?` (boolean), `relationship_type?` (string), `age_filter?` (object), `location_filter?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports various name formats, including those with prefixes and suffixes, and provides extensive customization options.

`full_name` (string), `delimiter?` (string), `output_format?` (string), `handle_prefixes?` (boolean), `handle_suffixes?` (boolean), `error_handling?` (string)

### `legislative_sponsor_query`

An advanced tool for querying legislative sponsorships, enabling users to identify co-sponsors of resolutions or bills alongside a specified primary sponsor, with additional filtering options for party affiliation, sponsorship status, and batch processing of multiple resolutions.

`primary_sponsor` (string), `resolution_id` (array), `legislative_body?` (string), `time_period?` (string), `party_affiliation?` (string), `sponsorship_status?` (string)

### `unique_letter_counter`

An advanced tool designed to count the number of unique letters in a given string, with enhanced options for case sensitivity, character exclusion, and character set specification.

`input` (string), `case_sensitive?` (boolean), `exclude_characters?` (array), `exclude_character_classes?` (array), `alphabetic_only?` (boolean), `character_set?` (string)

## task-095

[Вопрос 95](questions.md#task-095)

### `extract_first_letter`

An advanced tool for extracting the first letter from a list of names. It supports batch processing, customizable output formats, case sensitivity options, and enhanced error handling.

`names` (array), `output_format?` (string), `case_sensitive?` (boolean), `error_handling?` (string)

### `extract_first_name`

An advanced tool designed to extract the first name from a full name string. It supports complex name structures, multiple first names, and enhanced cultural adaptability by allowing custom title lists and handling special characters.

`full_name` (string), `delimiter?` (string), `ignore_titles?` (boolean), `custom_titles?` (array), `case_sensitive?` (boolean), `handle_special_characters?` (boolean), `multiple_first_names?` (boolean)

### `extract_last_name`

An advanced tool for extracting the last name from a full name string. It supports various naming conventions, including Western, Eastern, and compound last names, and can handle additional name components like middle names, titles, and special characters. The tool also offers options for case sensitivity and special character handling.

`full_name` (string), `name_format` (string), `include_titles?` (boolean), `case_sensitive?` (boolean), `handle_special_characters?` (boolean)

### `historical_genealogy_lookup`

An advanced tool designed to query and retrieve detailed genealogical information about historical figures, focusing on various familial relationships and contextual factors such as geographical location and data sources.

`figure_name` (string), `relationship_type` (string), `historical_period?` (string), `name_variants?` (array), `geographical_context?` (string), `data_sources?` (array)

### `historical_relationship_finder`

An advanced tool designed to find familial and social relationships of historical figures by querying multiple historical databases and records. It provides options to specify the type of relationship, handles variations in name spellings, and allows for detailed search criteria.

`figure_name` (string), `relationship_type` (string), `name_variations?` (array), `data_sources?` (array), `time_period?` (string), `location?` (string)

### `last_letter_extractor`

A tool designed to extract the last letter from a given string or list of strings. It is capable of handling names with special characters and provides options for additional functionalities, including case sensitivity, special character specification, and multiple last letter extraction.

`names` (array), `ignore_special_characters?` (boolean), `output_format?` (string), `case_sensitive?` (boolean), `special_characters?` (array), `multiple_last_letters?` (boolean)

### `string_concatenator`

An advanced tool for concatenating multiple strings with enhanced customization options. It supports special characters, trimming, case sensitivity, and provides multiple output formats.

`strings` (array), `separator?` (string), `output_format?` (string), `trim_whitespace?` (boolean), `case_sensitive?` (boolean), `prefix?` (string), `suffix?` (string)

## task-096

[Вопрос 96](questions.md#task-096)

### `prime_factorizer`

An advanced tool designed to calculate the prime factors of a given integer. It offers enhanced output customization, performance optimization options, and handles a wide range of edge cases including small numbers, large composites, and negative integers. The tool also provides detailed output options such as the count of each prime factor.

`number` (integer), `output_format?` (string), `optimization_level?` (string), `include_negative?` (boolean)

### `sports_draft_info_retriever`

An advanced tool designed to retrieve comprehensive draft information for sports figures, with a primary focus on NFL drafts. It provides functionalities to search by player name, sport, team, draft round, and position, returning detailed draft year and other relevant details.

`player_name` (string), `sport?` (string), `year_range?` (array), `exact_match?` (boolean), `team_name?` (string), `draft_round?` (integer), `position?` (string)

### `sports_family_relationships`

An advanced tool designed to retrieve familial relationships of sports figures, focusing on identifying various family members such as siblings, parents, and children of players. It allows for detailed filtering based on criteria such as draft picks, team associations, and player positions.

`player_name` (string), `team` (string), `draft_round` (integer), `relationship_type?` (string), `player_position?` (string), `active_years?` (array)

### `sum_calculator`

An advanced tool for calculating the sum of numbers in an array. It includes enhanced input validation, support for various numeric types, and expanded output customization options.

`numbers` (array), `output_format?` (string), `precision?` (integer), `ignore_nan?` (boolean)

## task-097

[Вопрос 97](questions.md#task-097)

### `advanced_string_concatenator`

An enhanced tool for concatenating strings or characters with advanced customization options. It supports complex delimiter patterns, case transformations, and flexible handling of edge cases like empty strings.

`inputs` (array), `delimiter?` (string), `ignore_empty?` (boolean), `case_transformation?` (string), `trim_whitespace?` (boolean)

### `extract_first_letter`

An advanced tool for extracting the first letter of a given string. It supports various string formats and lengths, offering extensive customization options including case sensitivity, whitespace handling, character set specification, and detailed error management.

`input` (string), `case_sensitive?` (boolean), `handle_empty?` (string), `default_character?` (string), `ignore_whitespace?` (boolean), `character_set?` (string), `error_message?` (string)

### `extract_first_name`

An advanced tool for extracting the first name from a full name string. It supports various name formats, delimiters, and provides options for handling middle names, initials, and common prefixes and suffixes, ensuring precise extraction.

`full_name` (string), `delimiter?` (string), `ignore_prefixes?` (boolean), `ignore_suffixes?` (boolean), `handle_middle_names?` (boolean), `initial_handling?` (string)

### `extract_last_name`

An advanced tool for extracting the last name from a full name string. It supports a wide range of name formats, cultural conventions, and additional options for handling complex name structures.

`full_name` (string), `name_format?` (string), `custom_delimiter?` (string), `case_sensitive?` (boolean), `handle_middle_names?` (boolean), `fallback_format?` (string)

### `first_letter_extractor_v2`

An enhanced tool designed to extract the first letter from a given string, suitable for names and other text inputs. This version includes advanced handling of various input scenarios and customizable output options.

`input` (string), `case_sensitive?` (boolean), `handle_empty?` (string), `trim_whitespace?` (boolean), `special_character_handling?` (string), `replacement_character?` (string)

### `founder_lookup`

An advanced tool designed to retrieve detailed information about the founder(s) of a specified company. It supports complex queries for various companies and provides extensive options for output customization.

`company_name` (string), `industry?` (array), `output_format?` (string), `founding_year?` (integer), `location?` (string)

### `sponsorship_query`

A sophisticated tool designed to retrieve the current sponsor of specified sports events. It accesses multiple real-time data sources to provide accurate and up-to-date sponsorship information. The tool is ideal for sports analysts, marketers, and event organizers who need detailed sponsorship insights.

`event_name` (array), `sport_type` (string), `date?` (string), `data_source?` (array), `location?` (string), `sponsorship_type?` (string)

## task-098

[Вопрос 98](questions.md#task-098)

### `ascii_converter_plus`

An enhanced tool for converting characters into their ASCII or Unicode code representations. It supports batch processing of multiple characters, includes input validation, and provides detailed error handling for invalid inputs. The tool also allows users to specify the encoding type (ASCII or Unicode) and includes options for handling extended ASCII characters.

`characters` (array), `encoding?` (string), `extended_ascii?` (boolean)

### `extract_first_name`

A refined tool designed to extract the first name from a full name string. It handles various naming conventions, including prefixes and suffixes, and supports multiple delimiters to ensure accurate extraction. The tool also accommodates names with multiple first names or initials.

`full_name` (string), `delimiter?` (string), `case_sensitive?` (boolean), `prefix_handling?` (boolean), `suffix_handling?` (boolean), `multiple_first_names?` (boolean), `custom_delimiter?` (string)

### `family_relationship_finder`

An advanced tool designed to retrieve detailed familial relationships of individuals, focusing on identifying parents, siblings, children, and extended family members. It accesses a comprehensive and customizable database of biographical, historical, and genealogical data.

`individual_name` (string), `relationship_type?` (string), `data_source?` (string), `time_period?` (string), `location?` (string), `include_extended_family?` (boolean)

### `get_last_letter`

An enhanced tool designed to extract the last letter from a given string or list of strings. It provides options for handling multiple inputs, customizing the output format, and includes additional features such as handling empty strings and providing metadata about the input.

`input` (array), `output_format?` (string), `handle_empty_strings?` (boolean), `metadata?` (boolean)

### `movie_director_lookup`

An advanced tool for retrieving the director of a specified movie. It supports various input formats, ensures accurate matching of movie titles, and allows filtering by language, release year, and director's nationality.

`movie_title` (string), `case_sensitive?` (boolean), `include_special_characters?` (boolean), `language?` (string), `release_year?` (integer), `director_nationality?` (string)

## task-099

[Вопрос 99](questions.md#task-099)

### `author_lookup`

An advanced tool for retrieving the author(s) of specified literary works. It supports queries for various formats, editions, languages, and publication years, ensuring accurate identification of authors. Enhanced search capabilities allow for more precise results.

`title` (string), `edition?` (string), `include_coauthors?` (boolean), `case_sensitive?` (boolean), `language?` (string), `publication_year?` (integer), `genre?` (string)

### `educational_background_finder`

An advanced tool designed to retrieve detailed educational background information for historical and contemporary figures. It queries a comprehensive database to provide nuanced details about the institutions attended by the individual, including the level of education and type of institution.

`person_name` (string), `time_period?` (string), `output_format?` (string), `education_level?` (string), `institution_type?` (string)

### `letter_counter`

An advanced tool for counting occurrences of specified letters in a given string. It includes options for case sensitivity, output customization, and additional features for detailed text analysis.

`input_string` (string), `letters` (array), `case_sensitive?` (boolean), `output_format?` (string), `ignore_whitespace?` (boolean), `ignore_special_characters?` (boolean)

## task-100

[Вопрос 100](questions.md#task-100)

### `enhanced_year_calculator`

An advanced tool designed to calculate subsequent years following a given year. It can handle any valid year input and provides options to calculate multiple sequential years or switch between different calendar systems.

`current_year` (integer), `number_of_years?` (integer), `calendar_system?` (string)

### `newspaper_publisher_lookup`

An advanced tool designed to find the publisher of a given newspaper. It queries a comprehensive database of newspapers and their publishers, providing accurate and up-to-date information. The tool now supports additional query parameters for enhanced precision and flexibility.

`newspaper_name` (string), `date?` (string), `output_format?` (string), `language?` (string), `region?` (string)

### `organization_founding_date_finder`

An advanced tool designed to retrieve various significant dates related to the founding and development of organizations. It accesses a comprehensive database of historical data and returns relevant dates based on specified criteria.

`organization_name` (string), `include_mergers?` (boolean), `output_format?` (string), `date_type?` (string), `historical_context?` (boolean)
