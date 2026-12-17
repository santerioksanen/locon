use crate::errors::{DecodeError, EncodeError};

pub trait Encode {
    /// Writes the canonical encoding; returns bytes written.
    fn encode(&self, out: &mut [u8]) -> Result<usize, EncodeError>;
}

pub trait Decode: Sized {
    /// Parses from the front of `input`; returns value and bytes consumed.
    fn decode(input: &[u8]) -> Result<Self, DecodeError>;
}

pub trait WireSize {
    const SIZE: usize;
}
