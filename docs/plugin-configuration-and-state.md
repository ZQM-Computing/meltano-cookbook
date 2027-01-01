# Plugin configuration and state handling

Meltano is a data integration framework built around Singer plugins:
extractors (taps) read from a source and emit records, loaders (targets)
write those records to a destination, and Meltano manages installation,
configuration, and execution. This page describes configuring plugins so a
pipeline is reproducible, and handling state so incremental runs behave
predictably. It complements the offline pattern in this repository, which
summarizes extractors and loaders from a bundled plugin fixture using the
Python standard library. A live Meltano project, plugin versions, and
destination behavior are not validated by this repository, so prove each
step with the releases you pin.

## A project is configuration plus locks

A Meltano project declares its plugins and their configuration in project
files that belong in version control. Each plugin should be pinned to a
specific version or revision, and the project's lock information committed
alongside, so that installing the project next month produces the same taps
and targets as today. Singer plugins are independent projects with their own
release cadence and quality; an unpinned plugin can change record schemas,
configuration keys, or state format between runs, and the failure will look
like a data problem rather than a dependency change. Treat a plugin upgrade
like any dependency upgrade: change the pin deliberately, run against a
disposable destination, compare schemas and row counts, then promote.

Keep environments separate. Meltano environments let the same project carry
different configuration for development and production; use them so that a
test run cannot write to a production destination because a default was left
in place. Source credentials and destination passwords come from environment
variables or a secret store at run time, never from committed project files.
Configuration that is not secret, such as which streams are selected or which
schema a loader writes to, belongs in the reviewed project files where a
change is visible in a diff.

## Selecting streams and fields

Most taps can discover the streams a source offers and let you select a
subset, including individual fields. Select deliberately. Replicating every
stream a source exposes imports data nobody needs, increases run time and
source load, and may copy personal or sensitive fields into a destination
with a wider audience. Review the discovered catalog, select the streams and
fields the use case requires, and revisit the selection when the source
schema changes. A tap that starts emitting a new field should not silently
widen what is stored; depending on the loader, new fields may create new
columns, be dropped, or fail the run, and you should know which behavior your
combination produces before it happens in production.

Replication method is per stream: full-table reads everything each run,
incremental reads from a bookmarked key, and log-based replication, where a
tap supports it, follows a database change log. Match the method to the
source's reliability. Incremental replication depends on the replication key
being monotonic and updated on every change; a table whose rows are edited
without touching the key column will drift from the destination without any
error. Where that risk exists, schedule periodic full refreshes or
reconciliation counts instead of trusting the bookmark forever.

## State: the bookmark is part of the data

State is how a tap remembers where it stopped, typically the last replication
key value per stream. Meltano stores state between runs, and its handling
decides whether an interrupted pipeline resumes cleanly or duplicates or
skips data. Know where state lives for your deployment, back it up with the
destination it describes, and never share one state store between two
pipelines writing to different destinations. Clearing state forces a fuller
re-read; that is a legitimate recovery tool, but its effect depends on the
loader: a loader that upserts on a primary key absorbs a re-read, while an
append-only load duplicates rows. Decide which you have before clearing
anything outside a disposable environment.

Test interruption behavior deliberately. Stop a run part-way, run it again,
and verify counts and duplicates. Many taps emit state only at intervals, so
a crash can replay a window of records; the destination design must tolerate
that replay, usually through primary-key upserts or downstream
deduplication. A pipeline that has never been interrupted in testing will
eventually be interrupted in production.

## Validation and failure modes

After each run, validate the destination rather than trusting the exit code:
row counts per stream against expectations, maximum replication key landed,
duplicate primary keys, and schema drift against the selected catalog. A run
that lands zero records because a source permission changed can still exit
cleanly in some plugin combinations. Monitor run duration and records
processed over time; a tap that suddenly reads the full table every run has
usually lost its state or its replication key, and the duration graph shows
it before users notice stale or duplicated data.

Common failures include expired source credentials, a destination schema
that rejects a new column type, a tap emitting records that do not match its
own declared schema, and version skew between a tap and target that disagree
about message formats. Keep plugin logs with the run record, because the tap
and target each report their half of the story. Finally, document each
pipeline's owner, source, destination, schedule, and downstream consumers in
the project. Meltano makes it easy to add another tap; the discipline that
keeps a project maintainable is recording why each one exists and proving,
on a schedule, that what lands still matches what was intended.
