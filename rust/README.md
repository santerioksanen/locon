# Locon

The autonomous self-propelled railway wagon (LOComotive wagON). All rust code lives here.

The code is organized into individual workspaces:
- vital: All vital code that must be reviewed. Compiled using Ferrocene (https://ferrocene.dev/)
- nonvital: Code not in vital path, does not require as through review

Nonvital code may always use modules from the vital workspace. The vital workspace cannot have any 3rd party dependencies, everything must be within the repo.
