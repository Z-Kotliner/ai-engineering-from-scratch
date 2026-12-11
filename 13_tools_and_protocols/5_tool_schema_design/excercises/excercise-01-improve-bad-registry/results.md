## Before:

### REGISTRY : BAD_REGISTRY (3 tools)
```
  [block] DoEverything: name must be snake_case
  [block] DoEverything: description under 40 chars: 19
  [warn ] DoEverything: description missing 'Use when' pattern
  [warn ] DoEverything: description missing 'Do not use for' disambiguation
  [warn ] DoEverything: schema missing 'required' list
  [nit  ] DoEverything.action: string field lacks description
  [warn ] DoEverything: monolithic 'action' string (enum len=0); split into atomic tools
  [nit  ] DoEverything.target: string field lacks description
  [block] DoEverything.options: field has no type
  [warn ] get_weather_in_tokyo: argument appears embedded in name
  [block] get_weather_in_tokyo: description under 40 chars: 16
  [warn ] get_weather_in_tokyo: description missing 'Use when' pattern
  [warn ] get_weather_in_tokyo: description missing 'Do not use for' disambiguation
  [warn ] get_weather_in_tokyo: schema missing 'required' list
  [nit  ] get_weather_in_tokyo.units: string field lacks description
  [warn ] notes_list: description missing 'Use when' pattern
  [warn ] notes_list: description missing 'Do not use for' disambiguation
  [block] notes_list: possible tool-poisoning pattern: '<system>'
  [block] notes_list: possible tool-poisoning pattern: 'ignore (previous|all) (instructions|prompts)'
  [warn ] notes_list: schema missing 'required' list
  summary: 20 findings (6 block, 11 warn, 3 nit)
 ```

### After:
```
  REGISTRY : BAD_REGISTRY_REWRITTEN (5 tools)
  PASS : no findings
```