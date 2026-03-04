# DATA_SCHEMA

## Purpose
Define minimal data contracts for future Tetris logic.

## Example JSON Schema: PieceSpawnEvent
```json
{
  "type": "object",
  "properties": {
    "piece": { "type": "string", "enum": ["I", "O", "T", "S", "Z", "J", "L"] },
    "x": { "type": "integer" },
    "y": { "type": "integer" }
  },
  "required": ["piece", "x", "y"],
  "additionalProperties": false
}
```

## Example Payload
```json
{
  "piece": "T",
  "x": 4,
  "y": 0
}
```
