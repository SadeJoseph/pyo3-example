use pyo3::prelude::*;
use pyo3::types::PyModule;

#[pyfunction]
fn filter_sum_above_threshold(data: Vec<f64>, threshold: f64) -> f64 {
    let mut total = 0.0;
    for x in data {
        if x > threshold {
            total += x;
        }
    }
    total
}

#[pymodule]
fn rust_hybrid(_py: Python<'_>, m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(filter_sum_above_threshold, m)?)?;
    Ok(())
}

