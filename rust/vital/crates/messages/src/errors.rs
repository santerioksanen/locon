#[derive(Debug)]
pub enum DecodeError {
    FieldTooShort,
    FieldDecodeError,
}

#[derive(Debug)]
pub enum EncodeError {
    BufferTooSmall,
}

#[derive(Debug)]
pub enum VerifyError {}
