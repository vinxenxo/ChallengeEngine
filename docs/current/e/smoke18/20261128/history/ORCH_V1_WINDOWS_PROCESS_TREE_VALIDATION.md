# Validación nativa pendiente — supervisor Windows Job Object

La rama Windows del supervisor utiliza `CreatePipe`, `CreateFileW("NUL")`, `CreateJobObjectW`, `SetInformationJobObject(JobObjectExtendedLimitInformation)`, `CreateProcessW` suspendido, `AssignProcessToJobObject` antes de `ResumeThread`, pipes dedicados de stdout/stderr, `WaitForSingleObject`, `TerminateJobObject` y `KILL_ON_JOB_CLOSE`. El código tiene ruta de fallback para terminar el proceso directo si falla la terminación de job y límites de espera; los handles se cierran en `finally`.

No se declara validación nativa en Linux. `py_compile` verifica sintaxis Python; las pruebas POSIX validan process groups, pero no sustituyen Windows.

Antes de armar G4 en Windows se requiere una prueba independiente, inocua y acotada:

1. Child que retorna 0 con stdout/stderr capturados.
2. Child que lanza descendiente y termina; Job Object debe eliminar el descendiente.
3. Timeout que termina todo el árbol.
4. Fallo de asignación al Job; el proceso suspendido no queda huérfano.
5. Comprobación de handles cerrados y ausencia de descendientes.

No usar Godot/FFmpeg/renderer para validar este mecanismo. Esta es una prueba de infraestructura y no consume autorización G5.
