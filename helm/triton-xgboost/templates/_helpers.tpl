{{- /* Common labels */ -}}
{{- define "triton-xgboost.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "triton-xgboost.fullname" -}}
{{- printf "%s-%s" (include "triton-xgboost.name" .) .Release.Name | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "triton-xgboost.labels" -}}
app.kubernetes.io/name: {{ include "triton-xgboost.name" . }}
helm.sh/chart: {{ .Chart.Name }}-{{ .Chart.Version }}
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end -}}
