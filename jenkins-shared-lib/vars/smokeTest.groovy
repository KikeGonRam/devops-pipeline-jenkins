// Uso: smokeTest(url: 'http://dind:8081', minutos: 2)
// Espera a que <url>/health responda. Si se agota el tiempo falla con error (FAILURE),
// en lugar de dejar el build como ABORTED, para que los post { failure { ... } } se ejecuten.
def call(Map cfg = [:]) {
    if (!cfg.url) {
        error 'smokeTest: falta el parámetro url'
    }
    int minutos = cfg.minutos ?: 2
    try {
        timeout(time: minutos, unit: 'MINUTES') {
            waitUntil(initialRecurrencePeriod: 3000) {
                return sh(script: "curl -fsS ${cfg.url}/health", returnStatus: true) == 0
            }
        }
    } catch (org.jenkinsci.plugins.workflow.steps.FlowInterruptedException e) {
        boolean porTiempo = e.causes.any { it instanceof org.jenkinsci.plugins.workflow.steps.TimeoutStepExecution.ExceededTimeout }
        if (!porTiempo) {
            throw e   // aborto manual de una persona: se respeta
        }
        error "smokeTest: ${cfg.url}/health no respondió en ${minutos} min"
    }
    echo "Smoke test OK en ${cfg.url}"
}
