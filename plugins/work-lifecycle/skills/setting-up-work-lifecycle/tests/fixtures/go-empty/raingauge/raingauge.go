// Package raingauge converts readings of a tipping-bucket rain gauge.
package raingauge

// Millimetres gives the rainfall for a number of bucket tips, where each tip
// stands for perTip millimetres.
func Millimetres(tips int, perTip float64) float64 {
	return float64(tips) * perTip
}
