package app.homeupkeep.maintenancelog.data

import android.content.Context
import androidx.room.Dao
import androidx.room.Database
import androidx.room.Delete
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Room
import androidx.room.RoomDatabase
import androidx.room.Upsert
import kotlinx.coroutines.flow.Flow

@Dao
interface VehicleDao {
    @Query("SELECT * FROM vehicles ORDER BY nickname COLLATE NOCASE")
    fun observeAll(): Flow<List<Vehicle>>

    @Query("SELECT * FROM vehicles WHERE id = :id")
    fun observe(id: Long): Flow<Vehicle?>

    @Query("SELECT * FROM vehicles WHERE id = :id")
    suspend fun get(id: Long): Vehicle?

    @Query("SELECT * FROM vehicles")
    suspend fun all(): List<Vehicle>

    @Upsert
    suspend fun upsert(v: Vehicle): Long

    @Query("UPDATE vehicles SET odometer = :odometer WHERE id = :id AND odometer < :odometer")
    suspend fun bumpOdometer(id: Long, odometer: Int)

    @Delete
    suspend fun delete(v: Vehicle)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(items: List<Vehicle>)

    @Query("DELETE FROM vehicles")
    suspend fun clear()
}

@Dao
interface TaskDao {
    @Query("SELECT * FROM tasks WHERE archived = 0 ORDER BY nextDue ASC")
    fun observeActive(): Flow<List<MaintenanceTask>>

    @Query("SELECT * FROM tasks WHERE id = :id")
    suspend fun get(id: Long): MaintenanceTask?

    @Query("SELECT * FROM tasks WHERE archived = 0")
    suspend fun active(): List<MaintenanceTask>

    @Query("SELECT * FROM tasks")
    suspend fun all(): List<MaintenanceTask>

    @Upsert
    suspend fun upsert(t: MaintenanceTask): Long

    @Delete
    suspend fun delete(t: MaintenanceTask)

    @Query("DELETE FROM tasks WHERE vehicleId = :vehicleId")
    suspend fun deleteForVehicle(vehicleId: Long)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(items: List<MaintenanceTask>)

    @Query("DELETE FROM tasks")
    suspend fun clear()
}

@Dao
interface RecordDao {
    @Query("SELECT * FROM records ORDER BY date DESC, id DESC")
    fun observeAll(): Flow<List<ServiceRecord>>

    @Query("SELECT * FROM records WHERE id = :id")
    suspend fun get(id: Long): ServiceRecord?

    @Query("SELECT * FROM records")
    suspend fun all(): List<ServiceRecord>

    @Upsert
    suspend fun upsert(r: ServiceRecord): Long

    @Delete
    suspend fun delete(r: ServiceRecord)

    @Query("DELETE FROM records WHERE vehicleId = :vehicleId")
    suspend fun deleteForVehicle(vehicleId: Long)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(items: List<ServiceRecord>)

    @Query("DELETE FROM records")
    suspend fun clear()
}

@Dao
interface FuelDao {
    @Query("SELECT * FROM fuel ORDER BY date DESC, odometer DESC")
    fun observeAll(): Flow<List<FuelEntry>>

    @Query("SELECT * FROM fuel WHERE id = :id")
    suspend fun get(id: Long): FuelEntry?

    @Query("SELECT * FROM fuel")
    suspend fun all(): List<FuelEntry>

    @Upsert
    suspend fun upsert(f: FuelEntry): Long

    @Delete
    suspend fun delete(f: FuelEntry)

    @Query("DELETE FROM fuel WHERE vehicleId = :vehicleId")
    suspend fun deleteForVehicle(vehicleId: Long)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(items: List<FuelEntry>)

    @Query("DELETE FROM fuel")
    suspend fun clear()
}

@Dao
interface AssetDao {
    @Query("SELECT * FROM assets ORDER BY name COLLATE NOCASE")
    fun observeAll(): Flow<List<HomeAsset>>

    @Query("SELECT * FROM assets WHERE id = :id")
    suspend fun get(id: Long): HomeAsset?

    @Query("SELECT * FROM assets")
    suspend fun all(): List<HomeAsset>

    @Upsert
    suspend fun upsert(a: HomeAsset): Long

    @Delete
    suspend fun delete(a: HomeAsset)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(items: List<HomeAsset>)

    @Query("DELETE FROM assets")
    suspend fun clear()
}

@Dao
interface ContractorDao {
    @Query("SELECT * FROM contractors ORDER BY favorite DESC, name COLLATE NOCASE")
    fun observeAll(): Flow<List<Contractor>>

    @Query("SELECT * FROM contractors WHERE id = :id")
    suspend fun get(id: Long): Contractor?

    @Query("SELECT * FROM contractors")
    suspend fun all(): List<Contractor>

    @Upsert
    suspend fun upsert(c: Contractor): Long

    @Delete
    suspend fun delete(c: Contractor)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(items: List<Contractor>)

    @Query("DELETE FROM contractors")
    suspend fun clear()
}

@Dao
interface ChecklistDao {
    @Query("SELECT * FROM checklist ORDER BY sort, id")
    fun observeAll(): Flow<List<ChecklistItem>>

    @Query("SELECT * FROM checklist")
    suspend fun all(): List<ChecklistItem>

    @Query("SELECT COUNT(*) FROM checklist")
    suspend fun count(): Int

    @Upsert
    suspend fun upsert(c: ChecklistItem): Long

    @Delete
    suspend fun delete(c: ChecklistItem)

    @Query("UPDATE checklist SET done = 0 WHERE season = :season")
    suspend fun resetSeason(season: Season)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(items: List<ChecklistItem>)

    @Query("DELETE FROM checklist")
    suspend fun clear()
}

@Database(
    entities = [Vehicle::class, MaintenanceTask::class, ServiceRecord::class, FuelEntry::class,
        HomeAsset::class, Contractor::class, ChecklistItem::class],
    version = 1,
    exportSchema = true,
)
abstract class AppDatabase : RoomDatabase() {
    abstract fun vehicles(): VehicleDao
    abstract fun tasks(): TaskDao
    abstract fun records(): RecordDao
    abstract fun fuel(): FuelDao
    abstract fun assets(): AssetDao
    abstract fun contractors(): ContractorDao
    abstract fun checklist(): ChecklistDao

    companion object {
        fun build(context: Context): AppDatabase =
            Room.databaseBuilder(context, AppDatabase::class.java, "homeupkeep.db").build()
    }
}
